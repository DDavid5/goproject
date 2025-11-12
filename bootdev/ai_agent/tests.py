from functions.write_file import  *

test_cases = [
    ("calculator", "main.py"),
    ("calculator", "pkg/calculator.py"),
    ("calculator", "/bin/cat"),
    ("calculator", "pkg/does_not_exist.py"),
]
# for working_dir,file in test_cases:
#     getter = get_file_content(working_dir,file)
#     print(getter)
write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
write_file(".", "prdel.txt", "wait, this isn't lorem ipsum")
# write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
write_file("calculator", "prdel/vajda.txt", "lorem ipsum dolor sit amet")
# write_file("calculator", "/tmp/temp.txt", "this should not be allowed")