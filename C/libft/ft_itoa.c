/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_itoa.c                                          :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: nben-ama <nben-ama@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/05 10:31:34 by nben-ama          #+#    #+#             */
/*   Updated: 2026/11/05 12:21:26 by nben-ama         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "libft.h"

int	len_mall(long num)
{
	int	len;

	len = 0;
	if (num == 0)
		return (1);
	if (num < 0)
		len++;
	while (num != 0)
	{
		num = num / 10;
		len++;
	}
	return (len);
}

char	*ft_itoa(int n)
{
	long	len;
	long	num;
	char	*result;

	len = len_mall(n);
	num = n;
	if (n < 0)
		num *= -1;
	result = malloc(sizeof(char) * (len + 1));
	if (!result)
		return (NULL);
	result[len] = 0;
	if (num == 0)
		result[0] = '0';
	else
	{
		while (len--, num != 0)
		{
			result[len] = (num % 10) + '0';
			num /= 10;
		}
		if (n < 0)
			result[len] = '-';
	}
	return (result);
}
