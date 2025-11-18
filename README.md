### Commands for running the project

#### Before running all commands, please select command prompt as terminal

```
uv init
```

```
uv pip list
```

```
uv python list
```

```
uv python install cpython-3.11.14-windows-x86_64-none (Select any from list to download and install)
```

#### Create a virtual environment
```
uv venv dora --python cpython-3.11.14-windows-x86_64-none
```

#### Activate the uv environment in cmd
```
Go to dora --> Go to Script --> Copy the path of activate.bat --> paste it to cmd terminal --> Enter
```

#### Install the packages
```
uv pip install package-name

OR

uv add package-name
```

#### Install the requirements
```
uv pip install -r requirements.txt
```

### Run the python script
```
uv run filename.py
```


