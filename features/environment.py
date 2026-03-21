from selenium import webdriver
import allure

def before_scenario(context, scenario):
    pass
    #context.driver = webdriver.Chrome()
    #context.driver.maximize_window()

def after_scenario(context, scenario):
    if scenario.status == "failed":
        screenshot = context.driver.get_screenshot_as_png()
        allure.attach(
            screenshot,
            name="Failure Screenshot",
            attachment_type=allure.attachment_type.PNG
        )
    if hasattr(context, "driver"):
        context.driver.quit()

