OrangeHRM - Apply Leave Test Automation
Overview
This project contains automated end-to-end tests for the Apply Leave feature of the OrangeHRM website using Playwright and Pytest. The test suite validates the complete leave application workflow, ensuring functionality and reliability.
Technologies Used

Python - Programming language
Playwright - Browser automation framework
Pytest - Testing framework
pytest-html - HTML report generation

Project Structure
Test automation of apply leave/
├── pages/                      # Page Object Model classes
│   └── Apply_leave.py         # Apply Leave page object
├── tests/                      # Test cases
│   └── test_leave_apply.py    # Apply leave test scenarios
├── Reports/                    # Test execution reports
│   └── report.html            # HTML test report
├── Requirements.txt            # Project dependencies
├── conftest.py                # Pytest configurations and fixtures
├── pytest.ini                 # Pytest settings
└── README.md                  # Project documentation
Prerequisites

Python 3.8 or higher
pip (Python package manager)

Installation

Clone the repository

bash   git clone <repository-url>
   cd "Test automation of apply leave"

Create a virtual environment (recommended)

bash   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate

Install dependencies

bash   pip install -r Requirements.txt

Install Playwright browsers

bash   playwright install
Running Tests
Run all tests
bashpytest
Run tests with HTML report
bashpytest --html=Reports/report.html --self-contained-html
Run tests in headed mode (visible browser)
bashpytest --headed
Run specific test file
bashpytest tests/test_leave_apply.py
Run with verbose output
bashpytest -v
Test Reports
After test execution, an HTML report is generated in the Reports/ folder. Open report.html in a browser to view:

Test execution summary
Pass/Fail status
Execution time
Screenshots (if configured)
Detailed logs

Features Tested

✅ Leave application form submission
✅ Form field validations
✅ Date selection and validation
✅ Leave type selection
✅ Comment/remarks functionality
✅ Successful submission confirmation

Design Pattern
This project follows the Page Object Model (POM) design pattern for better maintainability and reusability:

Page objects encapsulate page-specific elements and actions
Test files contain only test logic
Separation of concerns for easier updates

Configuration
Test configurations can be modified in:

pytest.ini - Pytest settings
conftest.py - Fixtures and test setup/teardown

Contributing
This project was created as part of a technical assessment. For any questions or improvements, please feel free to reach out.
Author
Murad039
