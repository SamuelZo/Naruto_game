# pip install cx_freeze
import cx_Freeze
executaveis = [ 
               cx_Freeze.Executable(
                   script="main.py", 
                   icon="bases/icone.png",
                    target_name="Naruto_game.exe"
                   ) ]
cx_Freeze.setup(
    name = "Naruto game",
    options={
        "build_exe":{
            "packages":["pygame"],
            "include_files":["bases","recursos","log.dat"]
        }
    }, executables = executaveis
)

# python setup.py build
# python setup.py bdist_msi