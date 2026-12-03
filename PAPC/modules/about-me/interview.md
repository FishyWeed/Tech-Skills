# about-me: interview

`about-me.md` holds the person's details for documents and forms. A model reads it only when a task needs them. The
breadcrumb is **New › about-me · question <N> of 3**. The tree is the full tree, with `about-me.md` marked `[>]`.

Before the first screen, say in a full sentence: "These details stay in your profile folder. Do not give me passwords
or national ID numbers. If the folder is in a git repository, keep this file out of it."

## Screen N-I1: which details

Question: "Which details do you want AI to fill in for you? Pick all that apply."

1. Name (full name and short name)
2. Student or staff ID, school or company, programme or role
3. Contact: email addresses and location
4. Education history
5. Work experience
6. Skills and languages
7. Links: GitHub, LinkedIn, a website and others
8. Other: write the group

## Screen N-I2: the values

For each group from N-I1, one group at a time, ask the person to write the values. Show an example of the format, for
example:

```
Full name: <your full name>
Student ID: <your ID>
University: <name>
```

Never ask for a password, a key, a bank number or a national ID number. If the person gives one, do not write it, and
say why.

## Screen N-I3: what to leave out

Question: "Which details should a model never fill in, so that you fill them in yourself?"

1. Phone number, date of birth, home address and national ID number (recommended)
2. Other: write the list
3. Nothing to add

Write the answer in the "Not in this file" line.
