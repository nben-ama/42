/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_lstclear.c                                      :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: nben-ama <nben-ama@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/05 10:31:55 by nben-ama          #+#    #+#             */
/*   Updated: 2026/11/05 10:31:57 by nben-ama         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "libft.h"

void	ft_lstclear(t_list **lst, void (*del)(void *))
{
	t_list	*to_free;

	if (!lst)
		return ;
	while (*lst)
	{
		to_free = *lst;
		*lst = (*lst)->next;
		del(to_free->content);
		free(to_free);
	}
	*lst = NULL;
}
