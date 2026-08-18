from functions.get_files_info import get_files_info

cases = [get_files_info("calculator", "."), get_files_info("calculator", "pkg"), get_files_info("calculator", "/bin"), get_files_info("calculator", "../")]

for case in cases:

    result = case
    print(result)

#    try:
#        result = case
#        print(result)
#    except Exception as e:
#        print(e)
