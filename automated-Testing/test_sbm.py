
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).with_name("sbm_testing.py")

def run_program(inputs):
    result = subprocess.run(
        [sys.executable, str(SCRIPT)],
        input="\n".join(inputs) + "\n",
        capture_output=True,
        text=True,
        timeout=10
    )

    assert result.returncode == 0, result.stderr
    return result.stdout

def test_user_registration():
    output = run_program([
        "1",
        "teststudent",
        "Test1234",
        "3"
    ])

    assert "registered successfully!" in output.lower()

def test_login_validation():
    output = run_program([
        "1",
        "teststudent",
        "Test1234",
        "2",
        "teststudent",
        "Wrong123",
        "2",
        "teststudent",
        "Test1234",
        "5"
    ])

    assert "invalid credentials!" in output.lower()
    assert "logged in as: teststudent" in output.lower()

def test_financial_calculations():
    output = run_program([
        "1",
        "teststudent",
        "Test1234",
        "2",
        "teststudent",
        "Test1234",
        "1",
        "1000",
        "Student finance",
        "1",
        "250",
        "Part-time job",
        "2",
        "400",
        "Rent",
        "2",
        "100",
        "Food",
        "3",
        "5"
    ])

    assert "Total Income: $1250.00" in output
    assert "Total Expense: $500.00" in output
    assert "Net Balance: $750.00" in output

def test_invalid_input_validation():
    output = run_program([
        "1",
        "teststudent",
        "Test1234",
        "2",
        "teststudent",
        "Test1234",
        "1",
        "abc",
        "1",
        "-100",
        "Invalid income",
        "2",
        "xyz",
        "2",
        "-50",
        "Invalid expense",
        "3",
        "5"
    ])

    assert output.count("Invalid input!") == 2
    assert output.count("Amount must be greater than zero!") == 2
    assert "Total Income: $0.00" in output
    assert "Total Expense: $0.00" in output
    assert "Net Balance: $0.00" in output

def test_boundary_values():
    output = run_program([
        "1",
        "teststudent",
        "Test1234",
        "2",
        "teststudent",
        "Test1234",
        "1",
        "0",
        "Zero income",
        "2",
        "0",
        "Zero expense",
        "1",
        "0.01",
        "Minimum income",
        "2",
        "0.01",
        "Minimum expense",
        "3",
        "5"
    ])

    assert output.count("Amount must be greater than zero!") == 2
    assert "Total Income: $0.01" in output
    assert "Total Expense: $0.01" in output
    assert "Net Balance: $0.00" in output
