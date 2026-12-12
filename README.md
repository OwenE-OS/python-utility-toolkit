# Python Utility Toolkit

A menu-driven collection of practical Python command-line utilities. Designed for Windows, Linux and macOS.

## Features
- **Password generator:** creates passwords with Python's `secrets` module.
- **File organiser:** previews proposed moves and requires confirmation before sorting files.
- **System information:** displays OS, processor, Python and home-disk information.
- **Text analyser:** counts words, characters, lines, sentences and common words.
- **IP analyser:** validates IPv4/IPv6 addresses and displays address properties locally.

## Requirements
- Python 3.10 or newer
- No third-party packages required

## Run
```bash
python main.py
```
On some systems use `python3 main.py`.

## File organiser safety
The organiser previews changes and requires you to type `YES` before moving files. Test it on a temporary folder first. It does not process subfolders recursively and skips destination-name conflicts.

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Roadmap
- [x] Initial command-line toolkit
- [x] File organiser confirmation
- [x] IPv4 and IPv6 analysis
- [ ] Add optional graphical interface
- [ ] Export text-analysis reports
- [ ] Add more system metrics

## Development transparency

This project was created with AI assistance using a vibe-coding workflow. AI tools helped generate and structure parts of the code and documentation. The project owner directs the work, reviews changes and is responsible for testing, understanding and maintaining the code.

AI-generated code can contain mistakes. Please review it before using it, especially before running the file organiser on important folders. Contributions, bug reports and suggestions are welcome.

## Contributing
Issues, suggestions and pull requests are welcome. Include a clear description and tests where practical.

## License
MIT. See [LICENSE](LICENSE).
