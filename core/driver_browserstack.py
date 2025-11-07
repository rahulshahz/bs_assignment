from selenium import webdriver
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
from config.config import BROWSERSTACK_USERNAME, BROWSERSTACK_ACCESS_KEY

def get_browserstack_driver(capabilities):

    caps = capabilities.copy()
    browser_name = caps.pop("browserName", "Chrome")

    bstack_options = caps.copy()
    bstack_options.update({
        "buildName": "El Pais Scraper",
        "projectName": "BrowserStack Assignment"
    })
    
    options = webdriver.ChromeOptions()
    options.set_capability("bstack:options", bstack_options)
    options.set_capability("browserName", browser_name)
    
    return webdriver.Remote(
        command_executor=f"https://{BROWSERSTACK_USERNAME}:{BROWSERSTACK_ACCESS_KEY}@hub-cloud.browserstack.com/wd/hub",
        options=options
    )