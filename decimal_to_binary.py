def convert_decimal_to_binary( decimal_num:int)->str:
    if decimal_num < 0:
        raise ValueError("decimal number can not be nagative")
    if decimal_num == 0:
        return 0
    binary_str = " "
    
    while decimal_num > 0:
        remainder = decimal_num % 2
        binary_str = str (remainder) + binary_str
        decimal_num = decimal_num //2
        
    return binary_str
         
if __name__ == "__main__":
    try:
        decimal_num:int = int(input("enter a decimal number"))
        binary_str = convert_decimal_to_binary(decimal_num)
        print(binary_str)
    except Exception as e:
        print(type(e).__name__)
        print(str(e).__name__)