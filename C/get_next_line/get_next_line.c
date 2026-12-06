/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   get_next_line.c                                    :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: nben-ama <nejem.ben-amara@learner.42.te    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/14 23:49:51 by nben-ama          #+#    #+#             */
/*   Updated: 2026/11/14 23:49:51 by nben-ama         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "get_next_line.h"

static char	*free_null(char **ptr)
{
	if (ptr && *ptr)
	{
		free(*ptr);
		*ptr = NULL;
	}
	return (NULL);
}

static char	*read_static_tab(int fd, char *static_tab)
{
	char	*buf;
	int		ret;

	buf = malloc(sizeof(char) * (BUFFER_SIZE + 1));
	if (!buf)
		return (NULL);
	ret = 1;
	while (!ft_strchr(static_tab, '\n') && ret > 0)
	{
		ret = read(fd, buf, BUFFER_SIZE);
		if (ret == -1)
		{
			free(buf);
			return (free_null(&static_tab));
		}
		buf[ret] = '\0';
		static_tab = ft_strjoin(static_tab, buf);
	}
	free(buf);
	return (static_tab);
}

static char	*extract_line(char *static_tab)
{
	int		i;
	int		len;
	char	*line;

	i = 0;
	if (!static_tab || !static_tab[i])
		return (NULL);
	len = 0;
	while (static_tab[len] && static_tab[len] != '\n')
		len++;
	if (static_tab[len] == '\n')
		len++;
	line = malloc(sizeof(char) * (len + 1));
	if (!line)
		return (NULL);
	while (i < len)
	{
		line[i] = static_tab[i];
		i++;
	}
	line[i] = '\0';
	return (line);
}

static char	*clean_static_tab(char *static_tab)
{
	int		i;
	int		j;
	char	*new_static_tab;

	i = 0;
	while (static_tab[i] && static_tab[i] != '\n')
		i++;
	if (!static_tab[i])
		return (free_null(&static_tab));
	new_static_tab = malloc(sizeof(char) * (ft_strlen(static_tab) - i + 1));
	if (!new_static_tab)
		return (free_null(&static_tab));
	i++;
	j = 0;
	while (static_tab[i])
		new_static_tab[j++] = static_tab[i++];
	new_static_tab[j] = '\0';
	free(static_tab);
	return (new_static_tab);
}

char	*get_next_line(int fd)
{
	static char	*static_tab;
	char		*line;

	if (fd < 0 || BUFFER_SIZE <= 0)
		return (NULL);
	static_tab = read_static_tab(fd, static_tab);
	if (!static_tab)
		return (NULL);
	line = extract_line(static_tab);
	static_tab = clean_static_tab(static_tab);
	return (line);
}
