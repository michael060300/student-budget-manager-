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

TECHNICAL REQUIREMENTS 

The student budget management system requires several software tools to operate effectively. Python is the main programming language used to develop the applications backend functions including users' registration, login authentication, income and expense recording, and a financial summary. 

       Google collab was used during development because it provides an online environment where python can be written, executed and tested without needing a code editor installed. Streamlit was used to develop the graphic interface, allowing users to interact with the application through a web browser rather than a command line interface 

 To run the application locally, users ae recommended to have python 3.10 installed together with a streamlit library. A stable internet connection is required when using google collab 

INSTALLATION 

Before running the Student Budget Management System, users must ensure that the required software has been installed correctly. 
      The first step involves downloading and installing Python from its official website. Once Python has been installed, users should access the project's GitHub repository and download the application files. The downloaded files should be extracted into a folder on the computer. The main application file is named sbm_code(2).py, which contains the Streamlit application code.          
      The next step is to install Streamlit using Python's package manager, pip. This can be achieved by opening a terminal and entering the appropriate installation command. If the project includes a requirements.txt file, users can install all required dependencies directly from that file. After completing these steps, the application should be ready to run. 

RUNNING THE APPLICATION 
  Once the installation process is complete, the Student Budget Management System can be launched through a terminal. Users must first navigate to the folder containing the Sbm_code.py file. The application can then be started by entering the Streamlit execution command. 
  When the application starts successfully, Streamlit normally opens the application in the user's default web browser. After opening the application, new users can register by creating a username and password. Existing users can log in using their registered credentials. Once logged in, users can record their income and expenses by entering financial amounts and descriptions. The system also provides financial summaries that allow users to review their recorded transactions and monitor their spending. 
    The Streamlit interface makes these features easier to access and use compared with the original command line application. Although Google Collab was used during development, running the completed Streamlit application locally is the recommended method because it provides a straightforward way to access the interface. 
 
MAINTENANCE 
Maintenance is an important aspect of the Student Budget Management System because it helps ensure that the application remains functional, reliable, and secure. One important maintenance activity involves reviewing and updating the Python code to identify errors and improve application performance. GitHub can be used to manage these changes, maintain previous versions, and support collaboration between group members. 
   Regular testing should also be carried out to ensure that important features, including registration, login, income recording, expense tracking, and financial summaries, continue to function correctly. Another maintenance requirement involves updating Python and Streamlit when necessary. Software updates can improve compatibility, address security vulnerabilities, and introduce additional functionality. 
  The current application uses Python dictionaries and Streamlit session state to manage user information and financial records. However, this approach does not provide permanent data storage across application restarts. Future improvements could include introducing a database to store user information permanently and implementing password hashing to improve account security. Additional features, such as monthly budget limits, spending notifications, and graphical financial reports, could also be introduced to improve the application's usefulness 

 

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
