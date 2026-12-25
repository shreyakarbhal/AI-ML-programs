import matplotlib.pyplot as plt 
months=["jan","feb","mar","apr","may"]
sales=[200,250,300,280,350]
plt.plot(months,sales)
plt.title("Montly sales trend")
plt.xlabel("Month")
plt.ylabel("sales")
plt.show()