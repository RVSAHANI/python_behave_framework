@api
Feature: API testing

Scenario: List_Users_TC01
 Given endpoint "/api/users?page=2"
 When user perform Get operation
 Then user can validate status code as "200"
 And page count should be "2"


Scenario Outline: List_Users_<TCName>
 Given endpoint "<path>"
 When user perform Get operation
 Then user can validate status code as "<status code>"
 And page count should be "<page>"
Examples:
  | path              | status code | page | TCName |
  | /api/users?page=2 | 200         | 2    | TC02   |
  | /api/users?page=1 | 200         | 1    | TC03   |


  Scenario: Get_Single_User_TC02
  Given endpoint "/api/users/2"
  When user perform Get operation
  Then user can validate status code as "200"
  And validate in response firstname should be Janet

Scenario: Create_User_TC03
  Given endpoint "/api/users"
  When user perform Post operation
  Then user can validate status code as "201"
  And validate response data


