# Python Utility Toolkit

A dark-themed desktop application containing practical Python utilities, built with Tkinter.

## Features
- Password generator using Python's `secrets` module.
- File organiser with folder picker, preview and confirmation before moving files.
- System information and home-directory disk usage.
- Text analyser for words, characters, lines, sentences and frequent words.
- IPv4/IPv6 address analyser.

## Requirements
- Python 3.10+
- Tkinter (included with most standard Windows Python installations)
- No third-party Python packages required

## Run
```bash
python main.py
```

## Safety
The file organiser only processes files directly inside the selected folder, shows a preview, and asks for confirmation before moving anything. Test it on a temporary folder before using it on important files.

## Development transparency
This project was developed with AI assistance using a vibe-coding workflow. AI tools helped generate and structure parts of the code and documentation. The project owner directs the work and is responsible for reviewing, testing, understanding and maintaining the code. AI-generated code can contain mistakes; review it before use.

## Roadmap
- [x] Initial command-line toolkit
- [x] Desktop graphical interface
- [ ] Add automated tests for GUI workflows
- [ ] Add exportable text analysis reports
- [ ] Package as a standalone Windows application

## License
MIT. See [LICENSE](LICENSE).

## Development notes

### Project structure

The application is split into small Python modules. `main.py` starts the program and delegates each menu option to a dedicated module. This keeps individual tools easier to understand, test and maintain.

### Password generation

The password generator uses Python's `secrets` module. This module is designed for security-sensitive random values and is a better choice for passwords than the general-purpose `random` module.

### Password length

Longer randomly generated passwords are generally harder to guess than short ones. The toolkit accepts lengths from 8 to 128 characters so users can choose a length that suits the service they are using.

### File organiser preview

The file organiser should show the proposed file moves before changing anything. Previewing the plan helps users catch an incorrect folder selection before files are moved.

### File organiser safety

Test file organisation on a temporary folder containing copies of sample files. Avoid experimenting on important folders until you have checked the proposed categories and destinations.

### File extensions

The organiser categorises files using their extensions, such as `.png`, `.pdf` and `.mp3`. Extensions are useful hints, but they do not prove what a file contains.

### Duplicate destinations

A destination-name conflict should never silently overwrite an existing file. The toolkit skips destinations that already exist so the user can resolve conflicts manually.

### System information

The system information tool uses Python's standard library to report operating system details, processor architecture, Python version and home-directory disk usage.

### Cross-platform paths

Using `pathlib.Path` helps the toolkit work with Windows, Linux and macOS path conventions without manually joining path strings.

### Disk usage

Disk usage values are reported in gibibytes by dividing byte counts by 1024 cubed. This is distinct from decimal gigabytes, which use powers of 1000.

### Text analysis

The text analyser counts words, characters, lines and approximate sentences. Sentence counting is heuristic because abbreviations and punctuation can make sentence boundaries ambiguous.

### Word frequency

Word-frequency analysis normalises words to lowercase before counting them. This means `Python` and `python` are treated as the same word in the frequency summary.

### IP address parsing

Python's `ipaddress` standard-library module validates IPv4 and IPv6 addresses without sending the address to an external service.

### Private IP addresses

Private IP ranges are intended for internal networks and are not directly globally routable. A private address such as `192.168.1.1` is common on home networks.

### IPv4 and IPv6

IPv4 addresses contain 32 bits, while IPv6 addresses contain 128 bits. Supporting both formats makes the IP analyser useful on modern mixed networks.
