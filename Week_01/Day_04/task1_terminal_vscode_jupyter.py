#!/usr/bin/env python
# coding: utf-8

# In[1]:


# Compare execution speed: list comprehension vs for loop
get_ipython().run_line_magic('timeit', '[x**2 for x in range(1000)]')

def square_loop():
    res = []
    for x in range(1000):
        res.append(x**2)
    return res

get_ipython().run_line_magic('timeit', 'square_loop()')


# ### Notebook vs `.py` File
# - Use a **Jupyter Notebook (`.ipynb`)** for exploratory data analysis and quick experiments with immediate output.
# - Use a **Jupyter Notebook** when combining formatted notes, headings, and charts in one document.
# - Use a **Python script (`.py`)** for production automation pipelines and reusable modules.
# - Use a **`.py` file** when debugging line-by-line or managing clean version history in Git.
# 

# 
