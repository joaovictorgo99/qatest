*** Settings ***
Documentation    This is a .robot file for web automation testing
Library    SeleniumLibrary

*** Variables ***
${browser}    chrome
${url}    https://realpython.com/

*** Test Cases ***
Web Automation Test
    Access Website
    Search Content
    Select Content
    Close Browser

*** Keywords ***
Access Website
    Open Browser    url=${url}    browser=${browser}
    Maximize Browser Window
    Title Should Be    Python Tutorials – Real Python
Search Content
    Input Text    locator=name:q    text=web automation
    Press Key    locator=name:q    key=\\13
    Wait Until Page Contains    text=results
Select Content
    Wait Until Element Is Visible    locator=xpath://*[@id="resultsArea"]/div[2]/div[12]/div/div/div[2]/h2/a
    Scroll Element Into View    locator=xpath://*[@id="resultsArea"]/div[2]/div[12]/div/div/div[2]/h2/a
    Click Element    locator=xpath://*[@id="resultsArea"]/div[2]/div[12]/div/div/div[2]/h2/a
    Wait Until Page Contains    text=A Practical Introduction to Web Scraping in Python