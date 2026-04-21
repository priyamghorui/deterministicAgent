from playwright.sync_api import sync_playwright, Playwright
import re

def text_exists(page, text):
    locator = page.get_by_text(text, exact=False)
    return locator.count() > 0
def run(playwright: Playwright):
    chromium = playwright.chromium 
    browser = chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://adamasknowledgecity.ac.in/student/dashboard")
  
    print("Page Title : ",page.title())
    page.wait_for_timeout(3000) 
   
    
    page.get_by_role("textbox", name="Registration No.").fill("YOUR REG NO. ") 
    page.wait_for_timeout(3000) 
    

    page.get_by_role("textbox", name="Password").fill("YOUR PASSWORD") 
    page.wait_for_timeout(3000) 
    
    page.get_by_role("button", name="Login").click() 
    page.wait_for_timeout(3000) 
    
 
    subjects=["Mini Project-I","Exploratory Data Analysis","Design and Analysis of Algorithms","Formal Language and Automata","Human Values and Professional Ethics","Introduction to Artificial Intelligence","Object Oriented Programming Lab","Exploratory Data Analysis Lab","Numerical Techniques Lab","Discrete Structures and Logic","Design and Analysis of Algorithms Lab","Object Oriented Programming"]
    for i in subjects:
        temp=1
        while(True):
            try:

                page.get_by_role("heading", name=i, exact=True).click() 
                page.wait_for_timeout(3000) 
                locator = page.get_by_text("Pending Feedback", exact=False)
                text = locator.first.inner_text()

                match = re.search(r"\d+", text)
                pending_count = int(match.group()) if match else 0
                print("Pending feedback count:", pending_count)
                if pending_count<1:
                    print("NO Feedback found")
                    page.get_by_text("Got it").click()
                    page.wait_for_timeout(3000) 
                    break
                elif pending_count==1:
                    page.get_by_text("Give Feedback", exact=True).click() #check it
                else:
                    page.get_by_text("Give Feedback").nth(temp).click()

                page.wait_for_timeout(3000) 
                if(text_exists(page,"×Feedback ErrorNo classes")==True):
                    # print("here",temp)
                    if temp>=2:
                        # print(">>here",temp)
                        break
                    temp=temp+1
                    continue
                page.locator("#yes_0_0").check()
                page.wait_for_timeout(1000) 
                page.locator("#yes_0_4").check()
                page.wait_for_timeout(1000) 
                page.get_by_role("button", name=" Submit Feedback").click()
                page.wait_for_timeout(3000)
            except Exception as e:
                print("ACTION FAILED:", e) 
                
        
        print("Feedback task Completed : ",i)
    print("All Feedback submission done , Prepare to log out ")
    page.wait_for_timeout(2000) 
    page.get_by_role("link", name=" Logout").click()
    input("Press Enter to close browser...")
    browser.close()

with sync_playwright() as playwright:
    run(playwright)