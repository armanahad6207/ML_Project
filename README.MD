# created aML Project folder

# Creating a virtual environment
#  in windows is 
python -m venv ven_name
python -m venv mlpro // to create a virtual environment
python --version to check python version

# Activate the virtual environment
./mlpro/Scripts/activate
or
Set-ExectionPolicy RemoteSigned -Scope CurrentUSer //if we get error while running ./mlpro/Scripts/activate

# to install all libraries from requirements file
cd backend
pip install -r requirements.txt

