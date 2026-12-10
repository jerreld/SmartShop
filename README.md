# SmartShop
# SmartShop: Rule-Based Customer Service Chatbot

SmartShop is a customer service chatbot for an online store. Customers type questions into a chat window on the store's website, and the chatbot answers questions about **shipping, returns, orders, products, store hours, and store information**.

The chatbot does not use machine learning. It uses **rule-based pattern matching**: each question is checked against keywords and regular expressions for each topic (intent), the topic with the highest score is chosen, and its predefined response is returned. Questions that don't match any topic get a fallback response.

## Group Members

| Name | Role |
|---|---|
| Nila Malal | Project Coordinator, Documentation & Testing |
| Rachael Huynh | Chatbot Logic Developer |
| Jerrel Durgin | Rules and Pattern Designer |
| Brishna Momand | User Interface Developer |

## Requirements

- Python 3.9 or newer
- Flask (installed in step 2 below)

## How to Run

**1. Download the project**

Clone the repository:

```
git clone <repository-url>
cd SmartShop
```

Or click **Code → Download ZIP** on GitHub, unzip it, and open a terminal in the unzipped folder.

**2. Install Flask**

```
pip install -r requirements.txt
```

(On Windows, if `pip` is not recognized, use `py -m pip install -r requirements.txt`.)

**3. Start the website**

```
python app.py
```

(On Windows, you can also use `py app.py`. On Mac/Linux, you may need `python3 app.py`.)

**4. Open the site**

Go to **http://127.0.0.1:5000** in your browser. Click the orange 💬 button in the bottom-right corner to open the chat.

To stop the server, press **Ctrl + C** in the terminal.

## Other Ways to Run

**Chat in the terminal (no website):**

```
python chatbot.py
```

This also prints each topic's score after every reply, which shows how the chatbot made its decision. Type `exit` to quit.

**Run the tests:**

```
python -m unittest discover -s tests
discover -s tests
```


No external datasets or open-source chatbot code were used. All rules and responses were written by our group.
