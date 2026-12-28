# Smart Household Tracker: Task List

Working pace: 2 hours a day

How to use: work top to bottom, finish one phase before starting the next. To tick a task, change `[ ]` to `[x]` on that line and save. New ideas go to the Parking Lot at the end, not into the current phase.

## Phase 0: Setup (Week 1)

- [x] Install Python and check it runs from the terminal
- [x] Install VS Code and the Python extension
- [x] Install Git and set your name and email
- [x] Create a free GitHub account
- [x] Create the project folder D:\SHT for both code and documents (save the proposal and this task list there as PDF or Word), and a GitHub repository for it
- [x] Make a virtual environment and install Django
- [ ] Run your first Django page ("Hello") in the browser
- [ ] Make your first Git commit and push it to GitHub
- [ ] Collect 15 to 20 bills and product photos from your phone into one test folder, from different shops

## Phase 1: Python and Django Basics (Weeks 1 to 4)

- [ ] Learn variables, lists, dictionaries, loops and functions
- [ ] Learn working with dates (the datetime module), since reminders depend on it
- [ ] Learn how Django URLs, views and HTML templates work
- [ ] Build a small practice page that takes a form input and shows it back
- [ ] Learn Django models and migrations with SQLite (create, read, update, delete) and try the built-in admin panel
- [ ] Learn the basics of Git: commit, push, branch

## Phase 2: Bill Scanning (Weeks 5 to 8)

- [ ] Install Tesseract and read text from one bill image using Python
- [ ] Try it on all test bills and note which ones read well and which do not
- [ ] Put the OCR code in one separate function (image in, text out), so it can be swapped for Google Vision later
- [ ] Write code to find the shop name, date, items and prices in the text
- [ ] Create database tables for purchases and items
- [ ] Build the upload page for a bill photo or screenshot
- [ ] Build the review screen where you can correct item names, prices and dates before saving
- [ ] Save the confirmed bill to the database
- [ ] Test again with all your bills and fix the common mistakes

## Phase 3: Manual Entry and Purchase History (Weeks 9 to 10)

- [ ] Build a simple form to add a purchase without a bill
- [ ] Build a page that lists all purchases, newest first
- [ ] Add edit and delete for any purchase
- [ ] Add search by item name
- [ ] Start using the app for real purchases every day

## Phase 4: Restock Reminders (Weeks 11 to 12)

- [ ] Group purchases by item (for example all jaggery purchases together)
- [ ] Calculate the average gap in days between purchases of each item
- [ ] Predict the next purchase date from the last purchase plus the average gap
- [ ] Build the "to buy soon" page showing items due in the next few days
- [ ] Let the user choose how many days before the date to be reminded
- [ ] Handle items with only one purchase (no gap yet) with a manual repeat period

## Phase 5: Categories and Monthly Report (Weeks 13 to 14)

- [ ] Add categories: grocery, clothing, cosmetics, baby care, medical
- [ ] Assign a category to each item, with the option to correct it
- [ ] Add a simple rule so common items get a category automatically
- [ ] Build the monthly report: total per category and overall total
- [ ] Add a pie or bar chart for the month
- [ ] Add a comparison with the previous month
- [ ] Add a separate medical expense total for the year

## Phase 6: Product Scan with Expiry Reminders (Weeks 15 to 17)

- [ ] Collect 15 to 20 photos of medicines and packaged products
- [ ] Read the text from these photos with OCR
- [ ] Find the expiry date near words like EXP, Use before and Best before
- [ ] Handle different date formats, such as 12/26 and DEC 2026
- [ ] Read the company name from the pack
- [ ] Build the confirmation screen where you check and correct the date
- [ ] Save the product with its expiry date
- [ ] Build the "expiring soon" page
- [ ] Let the user set the reminder period (for example 2 or 5 days before)

## Phase 7: WhatsApp Reminders (Weeks 18 to 19)

- [ ] Create a Meta developer account and a WhatsApp Business account
- [ ] Send one test message from Python
- [ ] Create and get approval for the message templates (restock, expiry, budget)
- [ ] Add a settings page to save more than one phone number
- [ ] For each number, choose which alerts it receives
- [ ] Add a scheduler that checks daily and sends the due reminders
- [ ] Test with two phone numbers

## Phase 8: Budget Planning (Weeks 20 to 21)

- [ ] Calculate the average monthly spend per category from past months
- [ ] Let the user set a monthly budget per category
- [ ] Show how much of each budget is used and how much is left
- [ ] Show the next month forecast, including items expected to run out
- [ ] Send a WhatsApp alert when a category is close to its budget

## Phase 9: Online Orders (Weeks 22 to 23)

- [ ] Download your Amazon order history report and look at its format
- [ ] Write an import for that report
- [ ] Read order and return confirmation emails (for example through Gmail)
- [ ] Add the imported orders to the purchase history
- [ ] Remove or mark an order when it is returned
- [ ] Do the same for Flipkart orders

## Phase 10: Testing and Going Live (Weeks 24 to 25)

- [ ] Test every feature with real data and note the bugs
- [ ] Fix the bugs and tidy the pages for phone screens
- [ ] Turn on Django's built-in login so only your family can see the data
- [ ] Move the database from SQLite to PostgreSQL and back it up
- [ ] Deploy to Render or PythonAnywhere
- [ ] Open the live link on your phone and desktop and test again
- [ ] Write a short README for the project on GitHub

## Phase 11: Interview Preparation (alongside Phase 10)

- [ ] Review the project proposal document
- [ ] Prepare a 2-minute explanation of the problem, the solution and your role
- [ ] Prepare to explain the phases, how you used Git, and how you handled risks
- [ ] Take screenshots of the working app for your presentation

## Parking Lot (ideas for later)

- Shared family shopping list
- Baby care alerts for diapers and formula
- Price tracker showing how prices change
- Switch Tesseract to Google Vision if accuracy is not enough
- Vaccination date reminders

## Weekly Habit

- [ ] Every weekend, commit your work to GitHub
- [ ] Every weekend, tick off finished tasks and check you are still on the plan
