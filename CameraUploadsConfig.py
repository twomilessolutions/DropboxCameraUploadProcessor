import os
from configparser import ConfigParser
from colorama import init, Fore
init()

def getConfigDirectory():
    """Pick a folder for the config file that is local to this machine,
    outside of Dropbox. Use the CONFIG_DIRECTORY environment variable if it
    is set and writable, otherwise the platform default."""
    candidates = []
    env_directory = os.environ.get("CONFIG_DIRECTORY", "").strip()
    if env_directory:
        candidates.append(env_directory)
    if os.name == "nt":
        app_data = os.environ.get("APPDATA", os.path.expanduser("~"))
        candidates.append(os.path.join(app_data, "CameraUploadsProcessor"))
    else:
        candidates.append(os.path.join(os.path.expanduser("~"), ".config", "CameraUploadsProcessor"))

    for candidate in candidates:
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    return candidates[-1]

class CameraUploadConfig:
    config_directory = getConfigDirectory()
    config_filename = "CameraUploadsProcessor.ini"
    config_file_full_path = os.path.join(config_directory, config_filename)
    camera_uploads_directory = ""
    config_section_name = "FILEPROCESSORCONFIGS"
    config_name = "camera_uploads_directory"

    def GetDirectory(self):
        if self.camera_uploads_directory == "":
            config_parser = ConfigParser()
            config_directory = getConfigDirectory()
            config_file_full_path = os.path.join(config_directory, self.config_filename)
            self.config_file_full_path = config_file_full_path

            if os.path.isfile(config_file_full_path):
                print(Fore.WHITE + "Config file exists:" + config_file_full_path) 
                
                print(Fore.WHITE + "reading config file")
                config_parser.read(config_file_full_path)
                print(Fore.WHITE + "config file read")

                file_processor_configs = config_parser[self.config_section_name]
                self.camera_uploads_directory = file_processor_configs[self.config_name]
            else:
                self.camera_uploads_directory = input(Fore.GREEN + "Please enter the full path to the camera uploads directory: ").strip()
                config_parser[self.config_section_name] = {
                    self.config_name: self.camera_uploads_directory
                }
                with open(config_file_full_path, 'w') as conf:
                    config_parser.write(conf)

        return self.camera_uploads_directory            
