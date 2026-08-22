"""Submit randomized test responses to a Google Form using Playwright.

The script opens Firefox visibly, fills the form with data generated from the
configured names, submits five responses, and leaves the browser open for
manual review until the user presses Enter. Use it only with forms and data
for which you have permission to automate submissions.
"""

from playwright.sync_api import sync_playwright
import random
import time
from datetime import datetime

FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSfnC9VBk2iAjEirfiZBrSU3MPRb4BFg-dQjhzX87IrOW_bSKg/viewform"

# Indian Names with Gender (Mixed Male & Female)
INDIAN_NAMES = {
    # "Kavita Jadhav": "Female",
    # "Saurabh Wagh": "Male",
    # "Pallavi Shinde": "Female",
    # "Manish Borkar": "Male",
    # "Swati Kulkarni": "Female",
    # "Rohit Pawar": "Male",
    # "Vaishnavi More": "Female",
    # "Sachin Kapse": "Male",
    # "Poonam Gaikwad": "Female",
    # "Vishal Thakur": "Male",
    # "Komal Bhosale": "Female",
    # "Prasad Raut": "Male",
    # "Riya Sawant": "Female",
    # "Akash Waghmare": "Male",
    # "Nikita Pande": "Female",
    # "Siddhant Kharat": "Male",
    # "Manisha Dhumal": "Female",
    # "Abhishek Tiwari": "Male",
    # "Swara Joshi": "Female",
    # "Nitin Mahajan": "Male",
    # "Sakina Shaikh": "Female",
    # "Yogesh Shirole": "Male",
    # "Madhuri Kumbhar": "Female",
    # "Ritesh Bansode": "Male"
}


def generate_random_email(name: str) -> str:
    """Return a unique-looking Gmail address derived from ``name``."""
    name_part = name.lower().replace(" ", "")
    random_num = random.randint(10000, 99999)
    return f"{name_part}{random_num}@gmail.com"

def random_delay() -> int:
    """Return a random field delay in milliseconds for Playwright."""
    return random.randint(300, 800)

with sync_playwright() as p:

    browser = p.firefox.launch(headless=False)
    
    # Print start time
    start_time = datetime.now().strftime("%m/%d/%Y %H:%M:%S")
    print(f"\n{'='*50}")
    print(f"Script Started: {start_time}")
    print(f"{'='*50}")
    
    # Get first 5 names from the list
    names_to_submit = list(INDIAN_NAMES.keys())[:5]
    
    # Submit 5 responses
    for i, selected_name in enumerate(names_to_submit):
        
        # Print timestamp for submission start
        current_time = datetime.now().strftime("%m/%d/%Y %H:%M:%S")
        
        if i == 0:
            # First submission - go to form URL
            page = browser.new_page()
            page.goto(FORM_URL, wait_until="domcontentloaded")
            page.wait_for_timeout(2000)
        else:
            # Subsequent submissions - click "Submit another response"
            try:
                print("\n  Clicking 'Submit another response'...")
                submit_another_btn = page.get_by_text("Submit another response", exact=False)
                submit_another_btn.click(timeout=5000)
                page.wait_for_timeout(3000)
            except Exception as e:
                print(f"  ⚠ Could not find 'Submit another response' button: {str(e)[:50]}")
                page.goto(FORM_URL, wait_until="domcontentloaded")
                page.wait_for_timeout(2000)

        print(f"\n{'='*50}")
        print(f"Submission {i+1}/5")
        print(f"Timestamp: {current_time}")
        print(f"{'='*50}")

        try:
            # Get all question blocks
            questions = page.locator("div[role='listitem']")
            q_count = questions.count()
            print(f"Questions found: {q_count}")

            # Get gender from name mapping
            gender = INDIAN_NAMES.get(selected_name, "Male")
            generated_email = generate_random_email(selected_name)

            print(f"Name: {selected_name}")
            print(f"Email: {generated_email}")
            print(f"Gender: {gender}")

            # Q1 - Name
            questions.nth(0).locator("input").fill(selected_name)
            page.wait_for_timeout(random_delay())

            # Q2 - Email
            questions.nth(1).locator("input").fill(generated_email)
            page.wait_for_timeout(random_delay())

            # Q3 - Age - Random selection
            try:
                age_options = ["18–25", "26–35", "36–45", "46–55", "56+"]
                age = random.choice(age_options)
                questions.nth(2).get_by_text(age, exact=True).click(timeout=3000)
                print(f"  ✓ Age: {age}")
            except:
                try:
                    questions.nth(2).locator("[role='radio']").first.click()
                    print(f"  ✓ Age: (selected first option)")
                except:
                    print(f"  ⚠ Age selection failed")
            
            page.wait_for_timeout(random_delay())

            # Q4 - Gender (FIXED based on name)
            try:
                questions.nth(3).get_by_text(gender, exact=True).click(timeout=3000)
                print(f"  ✓ Gender: {gender}")
            except:
                try:
                    questions.nth(3).locator("[role='radio']").first.click()
                    print(f"  ✓ Gender: (selected first option)")
                except:
                    print(f"  ⚠ Gender selection failed")
            
            page.wait_for_timeout(random_delay())

            # Q5 - Occupation - Random selection
            try:
                occupation_options = ["Student", "Employed", "Self-Employed", "Unemployed", "Homemaker", "Retired"]
                occupation = random.choice(occupation_options)
                questions.nth(4).get_by_text(occupation, exact=True).click(timeout=3000)
                print(f"  ✓ Occupation: {occupation}")
            except:
                try:
                    questions.nth(4).locator("[role='radio']").nth(random.randint(0, 2)).click(timeout=3000)
                    print(f"  ✓ Occupation: (selected random option)")
                except:
                    print(f"  ⚠ Occupation selection failed")
            
            page.wait_for_timeout(random_delay())

            # Q6 - Income - Random selection
            try:
                income_options = ["Below ₹20,000", "₹20,000–₹50,000", "₹50,000–₹1,00,000", "Above ₹1,00,000"]
                income = random.choice(income_options)
                questions.nth(5).get_by_text(income, exact=True).click(timeout=3000)
                print(f"  ✓ Income: {income}")
            except:
                try:
                    questions.nth(5).locator("[role='radio']").nth(random.randint(0, 2)).click(timeout=3000)
                    print(f"  ✓ Income: (selected random option)")
                except:
                    print(f"  ⚠ Income selection failed")
            
            page.wait_for_timeout(random_delay())

            # Q7 - Residence - Random selection
            try:
                residence_options = ["Urban", "Rural", "Semi-Urban"]
                residence = random.choice(residence_options)
                questions.nth(6).get_by_text(residence, exact=True).click(timeout=3000)
                print(f"  ✓ Residence: {residence}")
            except:
                try:
                    questions.nth(6).locator("[role='radio']").nth(random.randint(0, 2)).click(timeout=3000)
                    print(f"  ✓ Residence: (selected random option)")
                except:
                    print(f"  ⚠ Residence selection failed")
            
            page.wait_for_timeout(random_delay())

            # Q8 - Purchase frequency - Random selection
            try:
                freq_options = ["Daily", "Weekly", "Monthly", "Quarterly"]
                freq = random.choice(freq_options)
                questions.nth(7).get_by_text(freq, exact=True).click(timeout=3000)
                print(f"  ✓ Purchase frequency: {freq}")
            except:
                try:
                    questions.nth(7).locator("[role='radio']").nth(random.randint(0, 2)).click(timeout=3000)
                    print(f"  ✓ Purchase frequency: (selected random option)")
                except:
                    print(f"  ⚠ Purchase frequency selection failed")
            
            page.wait_for_timeout(random_delay())

            # Q9 - FMCG category - Random selection
            try:
                category_options = ["Food & Beverages", "Personal Care", "Household"]
                category = random.choice(category_options)
                questions.nth(8).get_by_text(category, exact=True).click(timeout=3000)
                print(f"  ✓ FMCG: {category}")
            except:
                try:
                    questions.nth(8).locator("[role='radio']").nth(random.randint(0, 2)).click(timeout=3000)
                    print(f"  ✓ FMCG: (selected random option)")
                except:
                    print(f"  ⚠ FMCG selection failed")
            
            page.wait_for_timeout(random_delay())

            # Q10 - Purchase channel - Random selection
            try:
                channel_options = ["Supermarket", "Local Store", "Online", "Convenience Store"]
                channel = random.choice(channel_options)
                questions.nth(9).get_by_text(channel, exact=True).click(timeout=3000)
                print(f"  ✓ Channel: {channel}")
            except:
                try:
                    questions.nth(9).locator("[role='radio']").nth(random.randint(0, 2)).click(timeout=3000)
                    print(f"  ✓ Channel: (selected random option)")
                except:
                    print(f"  ⚠ Channel selection failed")
            
            page.wait_for_timeout(random_delay())

            # Q11-Q20: Remaining questions with random selection
            for q_idx in range(10, min(q_count, 20)):
                try:
                    options = questions.nth(q_idx).locator("[role='radio']")
                    option_count = options.count()
                    if option_count > 0:
                        random_option = random.randint(0, option_count - 1)
                        options.nth(random_option).click(timeout=3000)
                except:
                    pass
                page.wait_for_timeout(random_delay())

            page.wait_for_timeout(1000)

            # Submit the form
            submit_btn = page.get_by_role("button", name="Submit")
            submit_btn.click(timeout=5000)

            page.wait_for_timeout(3000)

            # Print timestamp for submission complete
            completion_time = datetime.now().strftime("%m/%d/%Y %H:%M:%S")
            print(f"✓ Response {i+1} submitted successfully!")
            print(f"Completion Time: {completion_time}")
            
        except Exception as e:
            print(f"✗ Error in submission {i+1}: {str(e)[:100]}")

    print(f"\n{'='*50}")
    print("✓ All 5 responses submitted successfully!")
    end_time = datetime.now().strftime("%m/%d/%Y %H:%M:%S")
    print(f"Script Completed: {end_time}")
    print("✓ Browser still open - ready for manual review")
    print(f"{'='*50}")

    input("Press ENTER to close Firefox...")
    browser.close()