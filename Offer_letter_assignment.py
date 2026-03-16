city = input("Enter city: ")
name = input("Enter candidate name: ")
position = input("Enter position: ")
joining_date = input("Enter joining date: ")
package = input("Enter salary package: ")
email = input("Enter HR email: ")
hr_name = input("Enter HR manager name: ")

letter = f"""
{city}

Dear {name},

Subject: Offer of Employment for the position of {position}

We are delighted to extend this formal offer of employment to you for the position of
{position} at our organization. Based on your qualifications and the skills you demonstrated
during the recruitment process, we are confident that you will be a valuable addition to our
team.

As discussed, your expected date of joining is {joining_date}. Your total compensation package
will be {package}, which includes all salary components as per the company’s policy. Further
details regarding your compensation will be provided in your employment contract.

We expect you to bring your best efforts to help the company achieve its goals, and we are
committed to supporting your professional growth during your time with us.

Please confirm your acceptance of this offer by sending an email to {email} at your
earliest convenience. Should you have any queries regarding this offer, feel free to reach out
to us.

We look forward to having you onboard and are excited about the great things we can
accomplish together.

Sincerely,
{hr_name}
HR Manager
"""

print(letter)