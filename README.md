# TinyToken

TinyToken is a Python library for text tokenization, currently in early
development. The package can be installed and imported. Encoding and decoding
are not yet implemented.

## Development

From the repository root, create a virtual environment using Python 3.10 or
later. On Windows, run these commands in PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade "pip>=25.1"
python -m pip install -e . --group dev
```

## Verify the installation

```sh
python -m pytest -v
```

The smoke tests check that Python can import the package and read its
installed version.

## Build distributions

```sh
python -m build
```

The source archive and wheel are written to `dist/`. To verify a wheel,
install it in a separate environment and check the imported file location.

```python
import tinytoken
from importlib.metadata import version

print(tinytoken.__file__)
print(version("tinytoken"))
```

## License

TinyToken is distributed under the [MIT License](LICENSE).
