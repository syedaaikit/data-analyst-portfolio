# Titanic survival: exploratory data analysis

**Question:** which passenger characteristics were linked to survival?

**Data:** the Titanic passenger dataset from seaborn (891 passengers).

**Steps:** fill missing ages with the median and missing ports with the most common value, drop the mostly empty `deck` column, then compare survival by sex, ticket class and both.

![Survival by class and sex](images/survival_by_class_and_sex.png)

## Findings
- Women survived at about 74%, men at about 19%.
- Survival fell with ticket class: about 63% in first class, 47% in second, 24% in third.
- First- and second-class women mostly survived; men in second and third class had the lowest survival rates.

Built during my data analytics internship at Elevvo Pathways.
