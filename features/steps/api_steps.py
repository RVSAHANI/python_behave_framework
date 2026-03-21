import json

import requests
from behave import given, when, then

endpoint = "https://reqres.in"
apikey = "reqres_b024d4c73ec34d97814468e707883e2e"



import requests
from behave import given, when, then

@given('endpoint "{url}"')
def set_endpoint(context, url):
    url = endpoint + url
    context.url = url


@when('user perform Get operation')
def perform_get(context):
    headers = {
        "x-api-key": apikey
    }
    context.response = requests.get(context.url, headers=headers)
    print(json.dumps(context.response.json(), indent=4))
    context.response_json = context.response.json()

@when('user perform Post operation')
def perform_get(context):
    payload = {"name": "Ritwik", "job": "MD"}
    headers = {
        "x-api-key": apikey
    }
    context.response = requests.post(context.url, headers=headers,json=payload)
    print(json.dumps(context.response.json(), indent=4))
    context.response_json = context.response.json()


@then('user can validate status code as "{status_code}"')
def validate_status_code(context, status_code):
    actual_status = context.response.status_code
    expected_status = int(status_code)
    assert actual_status == expected_status, \
        f"Expected {expected_status}, but got {actual_status}"


@then('page count should be "{page_number}"')
def validate_page_count(context, page_number):
    actual_page = context.response_json.get("page")
    expected_page = int(page_number)
    assert actual_page == expected_page, \
        f"Expected page {expected_page}, but got {actual_page}"

@then('validate in response firstname should be Janet')
def validate_page_count(context):
    jd = context.response_json
    assert jd["data"]["first_name"] == "Janet"

@then('validate response data')
def validate_page_count(context):
    jd = context.response_json
    assert jd["name"] == "Ritwik"
    assert jd["job"] == "MD"
    assert "id" in jd
    assert "createdAt" in jd

