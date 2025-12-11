import shutil
from os import path, listdir, mkdir
file_types = {"txt":"Textfiles","json":"JSONfiles", "csv":"CSVfiles",
              "html":"HTMLfiles"}

def create_files(file_name, file_count, file_type, directory_path):
    try:
        for x in range(file_count):
            final_name = file_name + str(x) + "." + file_type
            open(path.join(directory_path, final_name), "wb")
    except Exception as error:
        print(error)

def create_directory(directory_name):
    try:
        if path.exists("All_files" + directory_name):
            return
        mkdir("All_files/" + directory_name)
    except Exception as error:
        print(error)

def move_files(ext):
    all_files = listdir("All_files")
    for file in all_files:
        if file.endswith("."+ext):
            if path.isdir(path.join("All_files", file_types[ext])):
                shutil.move("All_files/"+file, "All_files/"+file_types[ext])
            else:
                create_directory(file_types[ext])
                shutil.move("All_files/" + file, "All_files/" + file_types[ext])

def sort_files():
    for file in listdir("All_files"):
        move_files(ext=file.split(".")[-1])

#code without optimize
# def sort_files():
#     all_files = os.listdir("All_files")
#     for file in all_files:
#         if file.endswith(".txt"):
#             if os.path.isdir(os.path.join("All_files", file_types["txt"])):
#                 shutil.move("All_files/"+file, "All_files/"+file_types["txt"])
#             else:
#                 create_directory(file_types["txt"])
#         if file.endswith(".json"):
#             if os.path.isdir(os.path.join("All_files", file_types["json"])):
#                 shutil.move("All_files/"+file, "All_files/"+file_types["json"])
#             else:
#                 create_directory(file_types["json"])
#         if file.endswith(".csv"):
#             if os.path.isdir(os.path.join("All_files", file_types["csv"])):
#                 shutil.move("All_files/"+file, "All_files/"+file_types["csv"])
#             else:
#                 create_directory(file_types["csv"])
#         if file.endswith(".html"):
#             if os.path.isdir(os.path.join("All_files", file_types["html"])):
#                 shutil.move("All_files/"+file, "All_files/"+file_types["html"])
#             else:
#                 create_directory(file_types["html"])


def menu():

    while True:
        print("Welcome to Auto File Oragnizer"
              "\n1.Create files"
              "\n2.Sort Files")
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        user_choice = int(input("Enter your choice: "))
        match user_choice:
            case 1:
                file_name, file_count, file_type,directory_path = input("Enter file name,file count,file type,file_directory: ").split(",")
                create_files(file_name, int(file_count), file_type, directory_path)

            case 2:
                sort_files()

        user_choice = input("Do you want do it again?(y/n)")
        if user_choice == "y":
            continue
        else:
            break


if __name__ == "__main__":
    menu()