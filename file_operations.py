# import os
#
# def create_file(file_name, file_count, file_type, directory_path):
#     for x in range(file_count):
#         final_name = file_name + str(x) + "." + file_type
#         open(os.path.join(directory_path, final_name), "wb")
#
# def create_directory(directory_name):
#     try:
#         if os.path.exists("All_files" + directory_name):
#             return
#         os.mkdir("All_files/" + directory_name)
#     except Exception as error:
#         print(error)
#
# def create_files():
#     create_file(file_name="Textfile", file_count=10, file_type="txt", directory_path="All_files")
#     create_file(file_name="CSVfile", file_count=8, file_type="csv", directory_path="All_files")
#     create_file(file_name="JSONfile", file_count=12, file_type="json", directory_path="All_files")
#     create_file(file_name="HTMLfile", file_count=5, file_type="html", directory_path="All_files")
#
# def create_directories():
#     create_directory(directory_name="Textfiles")
#     create_directory(directory_name="CSVfiles")
#     create_directory(directory_name="JSONfiles")
#     create_directory(directory_name="HTMLfiles")
#
# if __name__ == "__main__":
#     directory_path = "All_files"
#     create_files()
#     create_directories()


file_name="filetext0.txt"
print(file_name.rsplit(".", 1)[1])
