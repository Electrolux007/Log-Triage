def main():
    sep_line()
    
def sep_line():
    line_count = 0
    invalid_line_index = []
    failed = {}
    flagged_names = {}
    
    while True:
        try:
            line = input()        
            line_count += 1
            time, name, result = line.strip().split(",")
            
            T, N, R = check_validity(time, name, result)
            flagged(T, N, R, failed, flagged_names)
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
            
            if len(flagged_names) == 0:
                print("Flagged: None")
            else:
                for x in flagged_names:
                    print(f"Flagged: {x} ({flagged_names[x]})")
            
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
        
def flagged(time, name, result, failed, flagged_names):
    if result == "fail":
        if name not in failed:
            failed[name] = 1
        else:
            for x in failed:
                if x == name:
                    failed[name] += 1
            
        for x in failed:
            if failed[x] >= 3:
                flagged_names[x] = failed[x]
            
    
main()