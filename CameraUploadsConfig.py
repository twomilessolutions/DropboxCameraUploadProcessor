import os
from configparser import ConfigParser
from colorama import init, Fore
init()

def getConfigDirectory():
    """Pick a writable folder for the config file. Prefer CONFIG_DIRECTORY from
    the .env file next to this script, then the platform default."""
    candidates = []
    env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    if os.path.isfile(env_path):
        try:
            with open(env_path, "r", encoding="utf-8") as env_file:
                for line in env_file:
                    line = line.strip()
                    if not line or line.startswith("#") or "=" not in line:
                        continue
                    key, value = line.split("=", 1)
                    if key.strip() == "CONFIG_DIRECTORY" and value.strip():
                        candidates.append(value.strip())
        except OSError:
            pass
    if os.name == "nt":
        candidates.append("C:\\python_config\\")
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
