print("SHOPPING BILL WITH DISCOUNT")

NAME=input("ENTER NAME:")
PRODUCT=input("PRODUCT NAME:")
PRICE=float(input("PRODUCT PRICE:"))
QUANTITY=float(input("PRODUCT QUANTITY:"))
DISCOUNT=float(input("ENTER DISCOUNT PERCENTAGE:"))
GST=float(input("ENTER GST PERCENTAGE:"))

#CALCULATION
Total_Price_before_Discount=(QUANTITY*PRICE)
Discount_Amount = (Total_Price_before_Discount * DISCOUNT) / 100
Price_After_Discount = Total_Price_before_Discount - Discount_Amount
GST_Amount_on_the_discounted_price=(Price_After_Discount*GST/100)
Final_Bill = Price_After_Discount + GST_Amount_on_the_discounted_price
print(f'''
      NAME:{NAME}
      PRODUCT:{PRODUCT}
      PRICE:{PRICE:.2F}
      QUANTITY:{QUANTITY}
      DISCOUNT:{DISCOUNT:.2F}
      GST:{GST:.2F}
      Price before Discount:{Total_Price_before_Discount}
      Price_After_Discount:{Price_After_Discount}
      GST_Amount_on_the_discounted_price:{GST_Amount_on_the_discounted_price}
      Final_Bill:{Final_Bill}
      ''')
