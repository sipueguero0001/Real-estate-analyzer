#Real Estate Analyzer
#Prompt user for a property sales value and return
#Continue prompting until we get a valid float

def getFloatInput(s_prompt):
    while True:
        #Show prompt and read a line from user
        #Added space for readability

        s_user_input = input(s_prompt + " ")
        try:
            #Attempt to convert string to float
            f_value + float(s_user_input)
            if f_value <= 0:
                    print ('Number greater then 0!')
                    continue
            return f_value

        except ValueError:
            print ('Enter a number greater then 0!')

def getMedian (L_sorted_values):
    #Compute median of sorted list
    #Determine how many items are in list
    i_count = len(L_sorted_values)
    #Defensive programming
    if i_count == 0:
        raise ValueError ('Median is undefined for empty list')
    #Integer midpoint
    i_mid = i_count // 2
    if i_count % 2 == 1:
        return float(L_sorted_values[i_mid])

    f_left_middle = L_sorted_values[i_mid-1]
    f_right_middle = L_sorted_values[i_mid]
    f_median = (f_left_middle + f_right_middle) / 2.0
    return f_median
    #60,70,80
def get_yes_no(s_prompt):
    while True:
        s_answer = input(s_prompt + " ") .strip()
        if s_answer in ("Y", "y"):
            return True
        elif s_answer in ("N", "n"):
            return False

def main ():
    print ('REAL ESTATE ANALYZER')
    #Create a list
    L_sales = []
    #Input loop for all entries
    while True:
        f_sales_price = getFloatInput('Enter property value: ')

        L_sales.append(f_sales_price)

        b_another = get_yes_no("Enter Y or N")
        if not b_another:
            break
    #Sort from smallest up
    L_sales.sort()
    #Print header
    print (f"\n With {len(L_sales)} entries:")

    for i_index, f_value in enumerate(L_sales, start=1):
        print(f"Property {i_index} ${f_value:,.2f}")

    #Min values
    f_min = min(L_sales)
    #Max
    f_max = max(L_sales)
    #Sum
    f_total = sum(L_sales)
    #Average
    f_average = f_total/len(L_sales)
    #Median
    f_median = getMedian(L_sales)
    #Comission
    f_comission = f_total * 0.03

    #OUTPUT
    print(f'Minimum: ${f_min:,.2f}')
    print(f'Maximum: ${f_max:,.2f}')
    print(f'Total: ${f_total:,.2f}')
    print(f'Average: ${f_average:,.2f}')
    print(f'Median: ${f_median:,.2f}')
    print(f'Comission: ${f_comission:,.2f}')

if __name__ == "_main_":
    main()
