from behave import given, when, then
from behave.api.pending_step import StepNotImplementedError
from selenium import webdriver
from selenium.webdriver.common.by import By

from pages.home_page import HomePage
from pages.login_page import LoginPage
from utils.excel_reader import ExcelReader


@given('user should be on login page')
def step_impl(context):
   print("Nirmala Sitaraman")
   context.test_data = ExcelReader.get_test_data("Data/Testdata.xlsx","Sheet1")
   print(context.test_data)

   context.row_data = ExcelReader.get_row_data(context)
   print("============================")
   print(context.row_data)
   #exit(1)
   context.driver = webdriver.Chrome()
   context.driver.get("http://localhost:100")


@when('user enters the valid credentials and click on login button')
def step_impl(context):
    lp = LoginPage(context.driver)
    #lp.login("admin","admin")
    print("============================")
    print(context.row_data["userid"])
    lp.login(context.row_data["userid"], context.row_data["password"])

@when('user enters the invalid credentials and click on login button')
def step_impl(context):
    lp = LoginPage(context.driver)
    lp.login(context.row_data["userid"], context.row_data["password"])

@then('user should be navigated to home page')
def step_impl(context):
    hp = HomePage(context.driver)
    hp.verifyHome()

@then('user should be navigated to login page')
def step_impl(context):
    lp = LoginPage(context.driver)
    lp.verifyUsername()

@then('user can see the error message')
def step_impl(context):
    lp = LoginPage(context.driver)
    lp.verifyErrorMsg()



@then('user can see the logout link')
def step_impl(context):
    hp = HomePage(context.driver)
    hp.verifyLogout()
    hp.clickLogout()



@when(
    'user enters the invalid credentials as username "{userid}" '
    'and password as "{password}" and click on login button'
)
def step_impl(context,userid,password):
    lp = LoginPage(context.driver)
    lp.login(userid, password)

