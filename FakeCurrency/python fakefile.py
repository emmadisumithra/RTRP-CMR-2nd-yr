# ================= IMPORTS =================
from tkinter import *
from tkinter import filedialog, messagebox
import tkinter
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.preprocessing import normalize
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn import svm
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from lightgbm import LGBMClassifier
from PIL import Image, ImageTk
import webbrowser

# ================= GLOBALS =================
global dataset, X, Y
global X_train, X_test, y_train, y_test
global classifier
global img_label

accuracy = []
precision = []
recall = []
fscore = []

class_labels = ['Genuine', 'Fake']

# ================= MAIN WINDOW =================
main = tkinter.Tk()
main.title("Fake Bank Currency Detection using ML")
main.geometry("1300x900")


# ================= IMAGE UPLOAD =================
def uploadNoteImage():
    global img_label
    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
    )

    if file_path:
        img = Image.open(file_path)
        img = img.resize((250, 120))
        img = ImageTk.PhotoImage(img)

        img_label.config(image=img)
        img_label.image = img
        text.insert(END, "Currency note image loaded successfully\n\n")


# ================= DATASET UPLOAD =================
def uploadDataset():
    global dataset
    text.delete('1.0', END)

    file = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
    if file == "":
        return

    dataset = pd.read_csv(file)
    text.insert(END, file + " loaded\n\n")
    text.insert(END, "Dataset Preview:\n")
    text.insert(END, str(dataset.head()) + "\n\n")

    try:
        label = dataset.groupby(dataset.columns[0]).size()
        label.plot(kind="bar", title="Class Distribution")
        plt.show()
    except:
        pass


# ================= PREPROCESSING =================
def DataPreprocessing():
    global X, Y, dataset
    global X_train, X_test, y_train, y_test

    text.delete('1.0', END)

    if dataset is None:
        messagebox.showerror("Error", "Please upload dataset first")
        return

    dataset.fillna(0, inplace=True)

    data = dataset.values
    X = data[:, 1:]
    Y = data[:, 0]

    X = normalize(X)

    X_train, X_test, y_train, y_test = train_test_split(
        X, Y, test_size=0.2, random_state=42
    )

    text.insert(END, "Preprocessing Completed\n")
    text.insert(END, f"Total Records: {X.shape[0]}\n")
    text.insert(END, f"Total Features: {X.shape[1]}\n\n")


# ================= MODEL EVALUATION =================
def evaluate_model(name, model):
    global classifier

    model.fit(X_train, y_train)
    pred = model.predict(X_test)

    classifier = model

    a = accuracy_score(y_test, pred) * 100
    p = precision_score(y_test, pred, average='macro') * 100
    r = recall_score(y_test, pred, average='macro') * 100
    f = f1_score(y_test, pred, average='macro') * 100

    accuracy.append(a)
    precision.append(p)
    recall.append(r)
    fscore.append(f)

    text.insert(END, f"{name} Accuracy  : {a:.2f}\n")
    text.insert(END, f"{name} Precision : {p:.2f}\n")
    text.insert(END, f"{name} Recall    : {r:.2f}\n")
    text.insert(END, f"{name} F1 Score  : {f:.2f}\n\n")


# ================= ALGORITHMS =================
def runKNN():
    evaluate_model("KNN", KNeighborsClassifier(n_neighbors=3))


def runNB():
    evaluate_model("Naive Bayes", GaussianNB())


def runDT():
    evaluate_model("Decision Tree", DecisionTreeClassifier())


def runSVM():
    evaluate_model("SVM", svm.SVC())


def runRF():
    evaluate_model("Random Forest", RandomForestClassifier())


def runLR():
    evaluate_model("Logistic Regression", LogisticRegression(max_iter=1000))


def runlightGBM():
    evaluate_model("LightGBM", LGBMClassifier())


# ================= GRAPH =================
def graph():
    if len(accuracy) == 0:
        messagebox.showerror("Error", "Run algorithms first")
        return

    df = pd.DataFrame({
        'Algorithm': ['KNN', 'NB', 'DT', 'SVM', 'RF', 'LR', 'LGBM'][:len(accuracy)],
        'Accuracy': accuracy
    })

    df.plot(x='Algorithm', kind='bar', title="Algorithm Comparison")
    plt.show()


# ================= PREDICTION =================
def predict():
    global classifier

    if classifier is None:
        messagebox.showerror("Error", "Run any algorithm first")
        return

    testFile = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
    if testFile == "":
        return

    test_dataset = pd.read_csv(testFile)
    test_dataset.fillna(0, inplace=True)

    original = test_dataset.values
    test_dataset = normalize(original)

    pred = classifier.predict(test_dataset)

    text.insert(END, "\n===== Prediction Results =====\n")
    for i in range(len(pred)):
        text.insert(
            END,
            f"Record {i+1} ==> {class_labels[int(pred[i])]}\n"
        )


# ================= GUI =================
def GUI():
    global text, img_label

    title = Label(
        main,
        text="Evaluation of Machine Learning Algorithms for Fake Currency Detection",
        bg='darkviolet',
        fg='gold',
        font=('times', 16, 'bold'),
        height=2,
        width=120
    )
    title.place(x=0, y=5)

    text = Text(main, height=30, width=100, font=('times', 12, 'bold'))
    text.place(x=10, y=80)

    img_label = Label(main)
    img_label.place(x=420, y=520)

    btn_font = ('times', 12, 'bold')

    Button(main, text="Upload Dataset", command=uploadDataset, bg='#ffb3fe', font=btn_font).place(x=900, y=100)
    Button(main, text="Data Preprocessing", command=DataPreprocessing, bg='#ffb3fe', font=btn_font).place(x=900, y=150)
    Button(main, text="Run KNN", command=runKNN, bg='#ffb3fe', font=btn_font).place(x=900, y=200)
    Button(main, text="Run Naive Bayes", command=runNB, bg='#ffb3fe', font=btn_font).place(x=900, y=250)
    Button(main, text="Run Decision Tree", command=runDT, bg='#ffb3fe', font=btn_font).place(x=900, y=300)
    Button(main, text="Run SVM", command=runSVM, bg='#ffb3fe', font=btn_font).place(x=900, y=350)
    Button(main, text="Run Random Forest", command=runRF, bg='#ffb3fe', font=btn_font).place(x=900, y=400)
    Button(main, text="Run Logistic Regression", command=runLR, bg='#ffb3fe', font=btn_font).place(x=900, y=450)
    Button(main, text="Run LightGBM", command=runlightGBM, bg='#ffb3fe', font=btn_font).place(x=900, y=500)
    Button(main, text="Comparison Graph", command=graph, bg='#ffb3fe', font=btn_font).place(x=900, y=550)
    Button(main, text="Predict Test Data", command=predict, bg='#ffb3fe', font=btn_font).place(x=900, y=600)
    Button(main, text="Upload Currency Note Image", command=uploadNoteImage, bg='#ffb3fe', font=btn_font).place(x=900, y=650)

    main.config(bg='forestgreen')
    main.mainloop()


# ================= START =================
dataset = None
classifier = None

if __name__ == "__main__":
    GUI()