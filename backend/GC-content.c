#include <stdio.h>
#include <string.h>
#include <ctype.h>

double gc_content(char * DNA)
{
  int gc = 0, total = 0, i;
  if(DNA == NULL)
    return 0.0;
  for(i = 0; DNA[i] != '\0'; i++)
  {
    if(DNA[i] == 'G' || DNA[i] == 'C')
      gc++;
    if (base == 'A' || base == 'C' || base == 'G' || base == 'T')
      total++; 
  }
  if(total == 0)
    return 0.0
  return ((double)gc/total)*100.0;
}
