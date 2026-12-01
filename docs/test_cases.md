# UI test cases

Test design for saucedemo.com. Status shows whether the case is automated in `tests/`.

| ID | Scenario | Expected result | Status |
|----|----------|-----------------|--------|
| UI-01 | Login with standard_user | Products page opens | Automated |
| UI-02 | Login with locked_out_user | "locked out" error | Automated |
| UI-03 | Login with empty, wrong and unknown credentials | Matching error message for each | Automated |
| UI-04 | Open /inventory.html without logging in | Access blocked with an error | Automated |
| UI-05 | Sort products by name and price | Order matches the selected option | Automated |
| UI-06 | Add and remove items | Cart badge count updates | Automated |
| UI-07 | Open a product, click Back to products | Products page, cart unchanged | Automated |
| UI-08 | Checkout with 3 items | Item total + tax = total | Automated |
| UI-09 | Cancel on the checkout form | Returns to the cart with items kept | Automated |
| UI-10 | Reset App State from the menu | Cart badge clears | Automated |
| UI-11 | Login with the username in uppercase | Login fails (case-sensitive) | Automated |
| UI-12 | Complete purchase | "Thank you for your order!" | Automated |
| UI-13 | Login as problem_user, open the products page | Product images are wrong or broken | Manual exploration |
| UI-14 | Login as performance_glitch_user and time the login | Login is noticeably slower | Manual exploration |
| UI-15 | Login as error_user and add all 6 items | Some buttons fail; note which | Manual exploration |
| UI-16 | Login as visual_user and compare the products page | Layout differences appear | Manual exploration |
| UI-17 | Add items, log out, log back in | Check whether the cart persists | Manual exploration |
| UI-18 | Click the footer social links | Each opens a new tab | Manual exploration |
| UI-19 | Enter special characters or a very long string in checkout fields | App does not crash | Manual exploration |

## Manual test case practice (write full steps and expected results)

1. Login page with a "Remember me" checkbox
2. Shopping cart: add, remove, change quantity, apply a coupon
3. Search box with suggestions
4. File upload that accepts only PDF files up to 5 MB
5. Date picker for flight booking
6. ATM withdrawal
