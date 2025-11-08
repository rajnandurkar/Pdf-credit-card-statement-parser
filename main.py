import pdfplumber
import os
import re
import sys 

def extract_all_text(pdf_path):
    """
    Opens a PDF file and extracts all text from all pages.
    """
    all_text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                text = page.extract_text(x_tolerance=2, layout=False) 
                if text:
                    all_text += text + "\n"
            return all_text
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return None

# --- CHASE PARSER ---
def parse_chase(text):
    """
    Parses the extracted text from a Chase statement.
    """
    print("--- Parsing Chase Statement ---")
    data = {}
    # ... [chase regex logic unchanged] ...
    due_date_pattern_1 = re.search(r"Payment Due Date: (\S+)", text)
    due_date_pattern_2 = re.search(r"Payment Due Date\n\S+\n(\S+)", text)
    if due_date_pattern_1:
        data['due_date'] = due_date_pattern_1.group(1)
    elif due_date_pattern_2:
        data['due_date'] = due_date_pattern_2.group(1)
    balance_pattern = re.search(r"New Balance \$(\S+)", text)
    if balance_pattern:
        data['new_balance'] = balance_pattern.group(1)
    min_payment_pattern = re.search(r"Amount Due: (\$\S+)", text)
    if min_payment_pattern:
        data['min_payment'] = min_payment_pattern.group(1)
    billing_cycle_pattern = re.search(r"Opening/Closing Date (\S+ - \S+)", text)
    if billing_cycle_pattern:
        data['billing_cycle'] = billing_cycle_pattern.group(1)
    account_num_pattern = re.search(r"Account Number: (XXXX XXXX XXXX \S+)", text)
    if account_num_pattern:
        full_masked_num = account_num_pattern.group(1)
        data['account_last4'] = full_masked_num.split(' ')[-1]
    
    print("--- Extracted Data (Chase) ---")
    print(f"Payment Due Date: {data.get('due_date')}")
    print(f"New Balance: {data.get('new_balance')}")
    print(f"Minimum Payment: {data.get('min_payment')}")
    print(f"Billing Cycle: {data.get('billing_cycle')}")
    print(f"Account Last 4: {data.get('account_last4')}")
    return data

# --- CITI PARSER ---
def parse_citi(text):
    """
    Parses the extracted text from a Citi statement.
    """
    print("--- Parsing Citi Statement ---")
    data = {}
    # ... [citi regex logic unchanged] ...
    client_name_pattern = re.search(r"Client Name: (.+)", text)
    if client_name_pattern:
        data['client_name'] = client_name_pattern.group(1)
    account_num_pattern = re.search(r"Account number: (.+)", text)
    if account_num_pattern:
        data['account_number'] = account_num_pattern.group(1)
    period_pattern = re.search(r"(\d{2}\.\d{2}\.\d{4}-\d{2}\.\d{2}\.\d{4})", text)
    if period_pattern:
        data['statement_period'] = period_pattern.group(1)
    iban_pattern = re.search(r"IBAN: (\S+ \S+ \S+ \S+ \S+ \S+)", text)
    if iban_pattern:
        data['iban'] = iban_pattern.group(1)
    balance_pattern = re.search(r"Turnover total\s+\S+\s+(\S+)", text)
    if balance_pattern:
        data['final_balance'] = balance_pattern.group(1)

    print("--- Extracted Data (Citi) ---")
    print(f"Client Name: {data.get('client_name')}")
    print(f"Account Number: {data.get('account_number')}")
    print(f"Statement Period: {data.get('statement_period')}")
    print(f"IBAN: {data.get('iban')}")
    print(f"Final Balance: {data.get('final_balance')}")
    return data

# --- BANK OF AMERICA PARSER ---
def parse_bofa(text):
    """
    Parses the extracted text from a Bank of America statement.
    """
    print("--- Parsing Bank of America Statement ---")
    data = {}
    # ... [bofa regex logic unchanged] ...
    name_pattern = re.search(r"(.+)\nAccount Summary", text)
    if name_pattern:
        data['customer_name'] = name_pattern.group(1).strip()
    else:
        name_pattern_2 = re.search(r"([A-Z\s]{10,})\n\d{4,} \w+", text)
        if name_pattern_2:
             data['customer_name'] = name_pattern_2.group(1).strip()
    account_num_pattern = re.search(r"Account Number: (\S+ \S+ \S+ \S+)", text)
    if account_num_pattern:
        data['account_number'] = account_num_pattern.group(1)
    period_pattern = re.search(r"for (June \d+, \d{4} to July \d+, \d{4})", text)
    if period_pattern:
        data['statement_period'] = period_pattern.group(1)
    begin_bal_pattern = re.search(r"Beginning balance on .*?(\$\S+)", text, re.DOTALL)
    if begin_bal_pattern:
        data['begin_balance'] = begin_bal_pattern.group(1)
    end_bal_pattern = re.search(r"Ending balance on .*?(\$\S+)", text, re.DOTALL)
    if end_bal_pattern:
        data['end_balance'] = end_bal_pattern.group(1)

    print("--- Extracted Data (BofA) ---")
    print(f"Customer Name: {data.get('customer_name')}")
    print(f"Account Number: {data.get('account_number')}")
    print(f"Statement Period: {data.get('statement_period')}")
    print(f"Beginning Balance: {data.get('begin_balance')}")
    print(f"Ending Balance: {data.get('end_balance')}")
    return data

# --- AMEX PARSER ---
def parse_amex(text):
    """
    Parses the extracted text from an American Express statement.
    """
    print("--- Parsing American Express Statement ---")
    data = {}
    # ... [amex regex logic unchanged] ...
    name_pattern = re.search(r"([A-Z\s]{10,})\nClosing Date", text)
    if name_pattern:
        data['customer_name'] = name_pattern.group(1).strip()
    closing_date_pattern = re.search(r"Closing Date (\S+)", text)
    if closing_date_pattern:
        data['closing_date'] = closing_date_pattern.group(1)
    account_ending_pattern = re.search(r"Account Ending (\S+)", text)
    if account_ending_pattern:
        data['account_ending'] = account_ending_pattern.group(1)
    balance_pattern = re.search(r"New Balance \$(\S+)", text)
    if balance_pattern:
        data['new_balance'] = balance_pattern.group(1)
    due_date_pattern = re.search(r"Payment Due Date (\S+)", text)
    if due_date_pattern:
        data['due_date'] = due_date_pattern.group(1)

    print("--- Extracted Data (Amex) ---")
    print(f"Customer Name: {data.get('customer_name')}")
    print(f"Closing Date: {data.get('closing_date')}")
    print(f"Account Ending: {data.get('account_ending')}")
    print(f"New Balance: {data.get('new_balance')}")
    print(f"Payment Due Date: {data.get('due_date')}")
    return data

# --- BARCLAYS PARSER (Now Implemented) ---
def parse_barclays(text):
    """
    Parses the extracted text from a Barclays statement.
    """
    print("--- Parsing Barclays Statement ---")
    data = {}

    # 1. Customer Name
    # Looks for "MARY A HOLLOWAY | Account Ending"
    name_pattern = re.search(r"(.+)\s\|\sAccount Ending", text)
    if name_pattern:
        data['customer_name'] = name_pattern.group(1).strip()

    # 2. Account Ending
    # Looks for "Account Ending 8455"
    account_ending_pattern = re.search(r"Account Ending (\d{4})", text)
    if account_ending_pattern:
        data['account_ending'] = account_ending_pattern.group(1)

    # 3. Statement Period
    # Looks for "Statement Period 08/22/18-09/21/18"
    period_pattern = re.search(r"Statement Period (\S+)", text)
    if period_pattern:
        data['statement_period'] = period_pattern.group(1)
        
    # 4. Statement Balance
    # Looks for "Statement Balance: $2,333.42"
    balance_pattern = re.search(r"Statement Balance: (\$\S+)", text)
    if balance_pattern:
        data['statement_balance'] = balance_pattern.group(1)
        
    # 5. Payment Due Date
    # Looks for "Payment Due Date: 10/18/18"
    due_date_pattern = re.search(r"Payment Due Date: (\S+)", text)
    if due_date_pattern:
        data['due_date'] = due_date_pattern.group(1)

    print("--- Extracted Data (Barclays) ---")
    print(f"Customer Name: {data.get('customer_name')}")
    print(f"Account Ending: {data.get('account_ending')}")
    print(f"Statement Period: {data.get('statement_period')}")
    print(f"Statement Balance: {data.get('statement_balance')}")
    print(f"Payment Due Date: {data.get('due_date')}")
    
    return data

# --- MAIN DISPATCHER ---
def parse_statement(pdf_path):
    """
    This is the main "brain" function.
    It extracts text and then decides which parser to use.
    """
    print(f"Reading file: {pdf_path}\n")
    extracted_text = extract_all_text(pdf_path)
    
    if not extracted_text:
        print("--- No text was extracted. ---")
        return

    text_lower = extracted_text.lower() 

    if "chase.com" in text_lower or "chase card services" in text_lower:
        final_data = parse_chase(extracted_text)
    elif "citibank" in text_lower or "citigroup.com" in text_lower:
        final_data = parse_citi(extracted_text)
    elif "bankofamerica.com" in text_lower or "bank of america" in text_lower:
        final_data = parse_bofa(extracted_text)
    elif "americanexpress.com" in text_lower or "american express" in text_lower:
        final_data = parse_amex(extracted_text)
    elif "barclaysus.com" in text_lower or "barclays" in text_lower:
        final_data = parse_barclays(extracted_text)
    else:
        print(f"--- Unknown statement type for {pdf_path} ---")
        print("--- Printing first 500 chars for debugging ---")
        print(extracted_text[:500])
        return

    print("\n--- Parsing Complete ---")

# --- Main execution ---
if __name__ == "__main__":
    print("--- Script starting... ---")
    
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        if not os.path.exists(file_path):
            print(f"Error: File not found at {file_path}")
        else:
            parse_statement(file_path)
    else:
        print("Error: Please provide a path to a PDF file.")
        print("Usage: python main.py sample_statements/some_file.pdf")

    print("--- Script finished. ---")