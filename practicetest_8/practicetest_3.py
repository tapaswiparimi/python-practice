'''
import os
print(os.getcwd())
print(os.listdir())
os.mkdir("my_folder")'''
import shutil
#shutil.copy("tasks.txt", "my_folder/tasks.txt")
#shutil.move("tasks.txt", "my_folder/tasks.txt")
shutil.rmtree("folder_tobe_deleted")