
# WhatsApp Bulk Message Composer

This is a website where you can paste a list of maximum 20 phone numbers and names. You write one message, and the website automatically sends the message to all numbers.

When you click a link, it opens WhatsApp on your computer with the message already typed out and the person's name already inside it. It saves you from copying and pasting manually!

## Prerequisite
- You have to use Desktop/Laptop.
- Python must be installed.
- You have to open local server in chrome/edges.
- You have to logged in Whatsapp where you open server.

## How it Works
- You Input: Maximum of 20 Numbers + 20 Names + 1 Message.

- Processes: Message replaces {name} with the real name.

- The Result: Autometically sends message to each numbers.

- It runs only locally.


## Features

- Send Autometic messages to known and unknown whatsapp numbers.
- Dashboard.
- Can see numbers of success and failure messages. 
- Fails message sends manually.


## Run Locally

Clone the project

```bash
  git clone https://github.com/Turjo535/WP-Automate-Message-Send-Project.git
```

Go to the project directory

```bash
  cd wp_message_project 
```
Install dependencies
```bash
  pip install -r requirments.txt
```

Start the server

```bash
  py manage.py runserver
```


