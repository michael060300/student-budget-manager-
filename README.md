# student-budget-manager-

A finance software with the aim of creating self awareness of finances and helping people manage it.

1. Project Description
The Student Budget Management System is a software application designed to help students manage their money more effectively. The application allows students to record their income, monitor their spending and keep track of their remaining balance. It provides a simple and organised way for students to manage their finances without having to calculate everything manually. The system is designed with students in mind, making it easy to use and understand.
2. Project Purpose
The main purpose of the Student Budget Management System is to help students develop better money management habits. Many students find it difficult to manage their finances because of expenses such as food, transport, accommodation and other personal needs. This application aims to make budgeting easier by allowing users to monitor how much money they receive and how much they spend. It also helps students become more aware of their spending habits and make better financial decisions.
3. Main Features
The application includes several features to help students manage their finances:
•	Income Tracking: Allows users to record money they receive, such as student loans, part-time jobs or other sources of income.
•	Expense Tracking: Allows users to record their daily expenses and monitor where their money goes.
•	Balance Management: Automatically calculates the remaining balance after income and expenses have been recorded.
•	Transaction History: Allows users to view their previous income and expenses.
•	Budget Monitoring: Helps users keep track of their spending and stay within their planned budget.
•	User-Friendly Interface: Provides a simple and easy-to-understand layout so students can navigate the application without difficulty.
4. Limitations
Although the Student Budget Management System provides useful budgeting features, it may have some limitations. Firstly, users must manually enter their income and expenses, which means incorrect information may affect the accuracy of their balance. Secondly, the application may not connect directly to users’ bank accounts, meaning transactions cannot be automatically updated. Another limitation is that the system depends on users regularly updating their financial information. If users forget to record their spending, the balance displayed may not be accurate. Finally, the application may have limited features compared to professional banking and financial management applications.
## Manual and Automated Testing

### Manual Testing

- Testing environment: Google Colab
- 12 manual test cases completed
- Normal, invalid and boundary value testing
- Registration, login, income, expenses, balance and logout
- Final results: 12/12 passed on the corrected testing version

### Defect Identification

- Four defects identified and corrected in the testing copy
- Indentation errors and undefined variables
- Failed tests investigated and retested

### Automated Testing

- Testing framework: pytest
- AT01: User registration
- AT02: Login validation
- AT03: Financial calculations
- AT04: Invalid input validation
- AT05: Boundary value testing
- Final results: 5/5 passed

### Running the Automated Tests

From the repository root, run:

```bash
cd automated-Testing
python -m pip install pytest
python -m pytest test_sbm.py -v
```

### Testing Evidence

- [Manual Testing Reports and Evidence](manual-testing/)
- [Automated Testing Reports and Evidence](automated-Testing/)
- [Automated Testing Pull Request](https://github.com/michael060300/student-budget-manager-/pull/1)

### Version Control

The automated testing files were uploaded using a separate automated-testing branch and successfully merged into the main branch through pull request #1.

### Testing Limitations

Testing was conducted on a separate corrected version of the application. Further testing is required to verify the final Streamlit application.
