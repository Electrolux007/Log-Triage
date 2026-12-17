def main():
    sep_line()
    
    
    
def sep_line():
    line_count = 0
    invalid_line_index = []
    
    while True:
        try:
            line = input()
            valid_lines = line_count - len(invalid_line_index)
        
            line_count += 1
            time, name, result = line.strip().split(",")
            
            valid_time,valid_name,valid_result = check_validity(time, name, result)
            
            # lines_per_hour(valid_lines, )
            
            continue
        
        except ValueError:
            invalid_line_index.append(line_count)


        except EOFError:
            print(f"Total number of lines: {line_count}")
            print(f"Number of Valid lines: {line_count - len(invalid_line_index)}")
            if len(invalid_line_index) == 0:
                print("None")
            else:
                print("Invalid", *invalid_line_index)
            break
            

# Can use the exceptions called in Outer Function
def check_validity(time, name, result):
        hour, minute = time.strip().split(":")
        hour = int(hour) ; minute = int(minute)
        name = name.strip().lower()
        result = result.strip().lower()

        if hour > 23 or minute > 59:
            # Using Raise keyword to invoke an error pretty fun lol
            raise ValueError
        
        if name == "" or result != "ok" and result != "fail":
            raise ValueError

        
        return time, name, result
        
    
main()