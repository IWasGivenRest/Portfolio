
# }
# function enter_venv() {
#   if [ -d "$PWD/.venv/" ]; then
#     read -p "Do you want to activate the virtual environment in $PWD? (y/n) " yn
#     case $yn in
#       [Yy]* ) source "$PWD/.venv/bin/activate";;
#       [Nn]* ) echo "Skipping virtual environment activation. ";;
#       * ) echo "Please answer yes or no."; enter_venv;;
#     esac
#   fi
# }
#
# cd () {
#   builtin cd "$@"
#   enter_venv
# }


# updated

# List of directories to check ##### Add any future folders you add for python and put them in quotes here so that this script checks for them
CHECK_DIRECTORIES=('Coding' 'Random' 'teaching-streamers-to-code')

# Function to check if current directory is in the list
is_in_check_directory() {
  for dir in "${CHECK_DIRECTORIES[@]}"; do
    if [[ "$(basename "$(pwd)")" == "$dir" ]]; then
      return 0
    fi
  done
  return 1
}

# Define the activate function
activate() {
  if is_in_check_directory; then
    if [ -d "$PWD/.venv/" ]; then
      read -p "Do you want to activate the virtual environment in $PWD? (y/n) " yn
      case $yn in
        [Yy]* ) source "$PWD/.venv/bin/activate";;
        [Nn]* ) echo "Skipping virtual environment activation. ";;
      esac
    else
      read -p "Do you want to create a new virtual environment in this directory? (y/n) " yn
      case $yn in
        [Yy]* ) python3 -m venv .venv; source .venv/bin/activate;;
        [Nn]* ) echo "Skipping virtual environment creation. ";;
      esac
    fi
  fi
}

# Override the cd function
cd() {
  builtin cd "$@"
  activate
}

