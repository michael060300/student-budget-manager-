# student-budget-manager-

A finance software with the aim of creating self awareness of finances and helping people manage it.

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
