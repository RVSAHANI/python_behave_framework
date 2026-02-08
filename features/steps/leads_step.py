from behave import when, then
from selenium.webdriver.common.by import By

from pages.home_page import HomePage
from pages.lead_page import LeadPage


@when(u'user click on new lead link')
def step_impl(context):
   context.driver.find_element(By.LINK_TEXT, "New Lead").click()
   hp = HomePage(context.driver)
   hp.clickNewLead()




@when(u'user fill the mandatory fields and click on save button')
def step_impl(context):
    ldp = LeadPage(context.driver)
    ldp.create_lead(context.row_data["lastname"], context.row_data["company"])


@then(u'lead should be created successfully')
def step_impl(context):
    ldp = LeadPage(context.driver)
    ldp.verify_label_lastname(context.row_data["lastname"])
    ldp.verify_label_company(context.row_data["company"])

