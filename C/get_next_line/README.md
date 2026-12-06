*This activity has been created as part of the 42 curriculum by nben-ama.*

# get_next_line

## Description

**get_next_line** is a C programming project developed as part of the 42 curriculum.

The goal is to implement a function capable of reading and returning a single line terminated by a newline character (`\n`), or reaching End-Of-File (EOF), from a given file descriptor across successive calls. This project deepens understanding of file I/O operations (`read`), dynamic memory allocation (`malloc`/`free`), buffer management, and the behavior of `static` variables in C.

## Project Content

### Core Function
Main entry point for reading line by line:
```text
get_next_line
```

### Static Helper Functions (`get_next_line.c`)
Internal functions managing buffer reading, line extraction, and static memory cleanup:
```text
read_static_tab, extract_line, clean_static_tab, free_null
```

### Utility Functions (`get_next_line_utils.c`)
String manipulation helpers adapted for dynamic buffer concatenation:
```text
ft_strlen, ft_strchr, ft_strjoin
```

## Algorithm & Technical Choices

To preserve unread data between consecutive function calls without losing the file offset, the implementation relies on a **`static char *static_tab`** pointer:

1. **Buffered Reading (`read_static_tab`)**: The function allocates a temporary buffer of size `BUFFER_SIZE + 1` and reads from the file descriptor `fd` in a loop until either a newline character (`\n`) is found in `static_tab` or `read()` returns `0`. Each newly read chunk is dynamically concatenated to `static_tab` via a modified `ft_strjoin` that automatically frees the previous pointer to prevent memory leaks.
2. **Line Extraction (`extract_line`)**: Once a `\n` or EOF is reached, the exact length up to and including the newline (if present) is computed, and a dedicated string is allocated and returned to the caller.
3. **Remainder Cleanup (`clean_static_tab`)**: Any characters located after the extracted `\n` are copied into a newly allocated string, the old `static_tab` is freed, and the pointer is updated to retain only the leftover bytes for the next call. If EOF is reached with no remaining data, `free_null` safely frees and resets `static_tab` to `NULL`.

This approach, reading fixed-size blocks (`BUFFER_SIZE`) rather than one byte at a time drastically reduces expensive system calls (`read()`).

## Instructions

### Compilation

Clone the repository and compile the project using the provided `Makefile` (which compiles with `-Wall -Wextra -Werror` and archives the object files):

```bash
make
```

Available Makefile commands:
```text
make or make all: Compile the object files and generate the get_next_line archive.
make clean: Remove object files (.o).
make fclean: Remove object files and the generated archive.
make re: Recompile everything from scratch.
```

To compile directly with a `main.c` test file and customize the buffer size at compile time:
```bash
cc -Wall -Wextra -Werror -D BUFFER_SIZE=42 main.c get_next_line.c get_next_line_utils.c -o gnl
./gnl
```

### Usage Example

```c
#include <fcntl.h>
#include <stdio.h>
#include "get_next_line.h"

int	main(void)
{
	int		fd;
	char	*line;

	fd = open("test.txt", O_RDONLY);
	if (fd < 0)
		return (1);
	while ((line = get_next_line(fd)) != NULL)
	{
		printf("%s", line);
		free(line);
	}
	close(fd);
	return (0);
}
```

## Resources

### References
* Youtube videos
* Co-working with a friend 

### AI Usage
* **Documentation & Structuring**: AI was used to help organize and format this `README.md` file. 
* **Debugging**: AI was used as a sounding board to review potential memory leak.