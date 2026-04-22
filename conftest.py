import allure
import pytest

from playwright.sync_api import Playwright, sync_playwright


def pytest_addoption(parser):
    """
        Adds command line options for test configuration.
        You can override these when running pytest or store defaults in pytest.ini.
        """
    parser.addoption("--browser", default="chromium", help="Browsers options: chromium, firefox, webkit")
    parser.addoption("--headed", action="store_true", help="Run in headed (visible) mode")
    parser.addoption("--base-url", default="https://globalsqa.com/angularJs-protractor/BankingProject/#/login",
                     help="Base URL for tests")
    parser.addoption("--video", default="retain-on-failure", help="Record video: on, off, retain-on-failure")
    parser.addoption("--screenshot", default="only-on-failure", help="Take screenshot: on, off, only-on-failure")
    parser.addoption("--tracing", default="retain-on-failure", help="Tracing: on, off, retain-on-failure")

    # # ini equivalents
    # parser.addini("browser", "Browser type", default="chromium")
    # parser.addini("headed", "Run browser in headed mode", default="false")
    # parser.addini("video", "Video recording option", default="off")


def get_config_value(config, option_name):
    """
    Helper to read configuration values.
    Tries to get from command line first, otherwise from pytest.ini.
    Supports both string and boolean options.
    """
    # Try command-line first
    cmd_value = config.getoption(option_name)
    if cmd_value is not None:
        return cmd_value

    # Fallback to pytest.ini
    if option_name == "headed":
        ini_value = config.getini(option_name)
        return ini_value.lower() == "true" if isinstance(ini_value, str) else ini_value
    else:
        return config.getini(option_name)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Captures the test result (pass/fail/skip) after each test.
    This is used later to decide whether to take screenshots or save traces.
    """
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)

@pytest.fixture(scope="function")
def browser_context(request):
    """
    Creates and manages the Playwright browser context.
    - Reads configuration (browser, headed mode, video settings)
    - Starts the Playwright browser
    - Enables video recording if configured
    - Cleans up automatically after each test
    """
    browser_name = get_config_value(request.config, "browser")
    headed_flag = get_config_value(request.config, "headed")
    video_option = get_config_value(request.config, "video")

    print(f"[OK] Starting browser: {browser_name}")
    print(f"[OK] Headless mode: {not headed_flag} (headed={headed_flag})")

    # playwright = sync_playwright().start()
    with sync_playwright() as playwright:
        if browser_name.lower() == "chromium":
            browser = playwright.chromium.launch(headless=not headed_flag)
        elif browser_name.lower() == "firefox":
            browser = playwright.firefox.launch(headless=not headed_flag)
        elif browser_name.lower() == "webkit":
            browser = playwright.webkit.launch(headless=not headed_flag)
        else:
            raise ValueError (f"[FAIL] Unsupported Browser: {browser_name}")

        if video_option in["on", "retain-on-failure"]:
            context = browser.new_context(record_video_dir="reports/videos")
        else:
            context = browser.new_context()
        yield context

        print(f"[CLEAN UP] Closing browser context and stopping Playwright...")
        context.close()
        browser.close()
        # playwright.stop()


@pytest.fixture(scope="function")
def page(request, browser_context):
    """
    Creates a new browser page for each test.
    - Navigates to the base URL
    - Starts tracing (if enabled)
    - Captures screenshots, traces, and videos for failed tests
    - Attaches all artifacts to Allure report
    """
    base_url = get_config_value(request.config, "base_url")
    screenshot_option = get_config_value(request.config, "screenshot")
    tracing_option = get_config_value(request.config, "tracing")
    video_option = get_config_value(request.config, "video")

    print(f"[INFO] Navigating to {base_url}")

    if tracing_option.lower() in ['on', 'retain-on-failure']:
        print(f"[TRACE] Tracing enabled. Capturing screenshots and actions...")
        browser_context.tracing.start(screenshots=True, snapshots=True, sources=True)

    page = browser_context.new_page()
    page.goto(base_url)
    yield page

    test_name = request.node.name
    test_failed = hasattr(request.node, "rep_call") and request.node.rep_call.failed
    # print(f"Failed? : {test_failed}")
    print(f"f[RESULT] Test '{test_name}' result: {'FAILED' if test_failed else ['PASSED']} ")

    if tracing_option.lower() in ['on', 'retain-on-failure']:
        trace_path = f"reports/traces/{test_name}_trace.zip"
        browser_context.tracing.stop(path=trace_path)
        print(f"Trace Saved: {trace_path}")

    if test_failed and screenshot_option.lower() in ['on', 'retain-on-failure']:
        screenshot_path = "reports/screenshots/{test_name}.png"
        page.save_screenshot(path=screenshot_path)
        print(f"Screenshot Saved: {screenshot_path}")

        allure.attach_file(
            path = screenshot_path,
            name = f"{test_name}_screenshot",
            attachment_type=allure.attachment_type.PNG
        )
        print(f"[ATTACHED] Screenshot attached to Allure")

    # if test_failed and video_option.lower() in ['on', 'retain-on-failure']:
    #     video_path = page.video_path() if page.video else None
    #     if video_path and Path(video_path).exists():
    #         allure.attach(
    #             path = video_path,
    #             name = f"{test_name}_video",
    #             attachment_type=allure.attachment_type.WEBM
    #         )
    #     print(f"[ATTACHED] Video attached to Allure")




