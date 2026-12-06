*This activity has been created as part of the 42 curriculum by nben-ama*

# Libft

## Description

Libft is a C library developed as part of the 42 curriculum.

The goal is to recreate standard C library functions and implement additional utility functions to better understand memory management, string manipulation, and linked lists.

The library is compiled into libft.a and is set to be reused in future C projects.

## Library Content

Part 1 - Libc Functions

Reimplementations of standard C library functions:

    ft_isalpha, ft_isdigit, ft_isalnum, ft_isascii, ft_isprint
    ft_toupper, ft_tolower 
    ft_strlen, ft_strchr, ft_strrchr, ft_strncmp, ft_strnstr
    ft_strlcpy, ft_strlcat
    ft_memset, ft_bzero, ft_memcpy, ft_memmove, ft_memchr, ft_memcmp
    ft_atoi, ft_calloc, ft_strdup


Part 2 - Additional Functions

Utility functions for string manipulation, memory allocation, and output:

    ft_substr, ft_strjoin, ft_strtrim, ft_split
    ft_itoa, ft_strmapi, ft_striteri
    ft_putchar_fd, ft_putstr_fd, ft_putendl_fd, ft_putnbr_fd


Part 3 - Linked Lists

Functions for creating and manipulating linked lists:

    ft_lstnew, ft_lstadd_front, ft_lstsize, ft_lstlast
    ft_lstadd_back, ft_lstdelone, ft_lstclear
    ft_lstiter, ft_lstmap


# Instructions

Clone the repository and compile the library:

make

This generates the libft.a static library.

Available Makefile commands:

    make or make all: Compile the library.
    make clean: Remove object files.
    make fclean: Remove object files and the library.
    make re: Recompile everything.


To use the library in a C project:

cc main.c -L. -lft -o program

Include libft.h in your source files.

Resources

    C manual pages (man)
    C reference
    Youtube videos
    Co-working with a friend of mine 

AI Usage

AI was used to help structure and write this README documentation and to create some of the more tedious tests of the lists functions.