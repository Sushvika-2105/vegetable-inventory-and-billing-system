##vegmart project##

veg=['potato','brinjal','onion']
quantity=[20,15,30]
price=[30,20,30]
original_price=[20,15,20]
customer_veg=[]
veg_qty=[]
customer_name=[]
customer_number=[]
customer_amount=[]
selling_veg=[]
sel_veg_price=[]
Total_Amount=0

Profit=0
sold_veg=[]
sold_qty=[]
while True:
  print('1  shopkeeper')
  print('2  customer')
  sel=int(input('select one above: '))
  if sel==1:
   while True:
    print('1.add item')
    print('2.remove item')
    print('3.update item')
    print('4.view inventory')
    print('5.view users details')
    print('6.view report')
    print('7.total revenue itemized profit')
    print('8.exit')
    ch=int(input('enter choice: '))
    if ch==1:
       while True:
         
         item=input('Enter the item name:')
         
         if item not in veg:
              
         
              Item_Qty=float(input("Enter the Quantity: "))
              Item_price=int(input("Enter the Price per KG: "))
              Item_Original_price=int(input("Enter the Original_price per KG: "))
              veg.append(item)
              quantity.append(Item_Qty)
              price.append(Item_price)
              original_price.append(Item_Original_price)
              
              print(item,'is added')
         else:
              print(item,'is alreay in veg')
         stop=input('do you want to add any item to cart(yes/no):')
         if stop=='no':
            break
       
        
    if ch==2:
     while True:
       item=input('eneter which vegitable do you want to remove: ')
       if item in veg:
         idx=veg.index(item)
         veg.pop(idx)
         quantity.pop(idx)
         price.pop(idx)
         original_price.pop(idx)
         
         print(item,'is removed from list')
         stop=input('do you want to remove any other item from cart(yes/no):')
         if stop=='no':
            break
       else:
         print(item,'is not available to remove')
    if ch==3:
     while True:
      item=input('enter which vegitable do you want to update:')
      if item in veg:
        idx=veg.index(item)
        ch_qnty=input('do you want to update the item quantity(yes/no):')
        if ch_qnty=='yes':
           new_quantity=float(input('enter quantity to update item quantity :'))
           quantity[idx]=quantity[idx]+new_quantity
           print('new quantity updated')
        ch_price=input('do you want to update the price of this item(yes/no):')
        if ch_price=='yes':
            new_price=int(input('enter new price to update:'))
            price[idx]=price[idx]+new_price
        ch_original_price=input('do you want to update original_price(yes/no):')
        if ch_original_price=='yes':
            new_original_price=int(input('enter original price to update:'))
            original_price[idx]=original_price[idx]=new_original_price
        
        stop=input('do you want to modify any item quantity or price(yes/no):')
        if stop=='no':
           break
        
        else:
          print('Invalid Input \nPlease enter valid input')
        
      else:
         print(item,'not available')
     
        
        
    if ch==4:
      
         print(f'Vegname  Quantity  price')
         for vname, qty, prc in zip(veg, quantity, price):  
            print(vname, '-', qty, 'kgs', '-', prc, 'per kg')

    if ch==5:
      for k,v,c in zip(customer_name,customer_number,customer_amount):
        print(k,'-',v,'-',c)
    if ch==6:
         
      for k,v,m,n in zip(veg,quantity,price,original_price):
         print(k,'-',v,'kgs','-',m,'rs', n,'original price')
    if ch==7:
      total_price=0
      print("totalprofit-",Profit)
      for i, j in zip(sold_veg, sold_qty):
         if i in veg:
            idx = veg.index(i)
            total_price = j * (price[idx] - original_price[idx])
            print(i, '-', total_price)
         else:
            print(f"{i} was sold but is no longer in inventory. Cannot calculate profit.")
      
    if ch==8:
     stop=input('do you want to exicute(yes/no):')
     if stop=='yes':
       break


  if sel==2:
    while True:
      print('1.add cart')
      print('2.remove cart')
      print('3.modify cart')
      print('4.view cart')
      print('5.biling')
      print('6.exit')
      ch=int(input('select one option from above:'))
     
      if ch==1:
        while True:
           print(f'vegname quantity  price')
           for k,v,c in zip(veg,quantity,price):
             print(k,'-',v,'-',c,'per kg')
           item=input('which item do you want to add your cart:')
           if item in veg:
             if item in customer_veg:
               print('you are already added this',item)
               stop=input('do you want to add any other item to your cart(yes/no):')
               if stop=='no':
                 break
             idx=veg.index(item)
             
             customer_veg.append(item)
               
             qty=float(input('how much:'))

             if qty<=quantity[idx]:
                  veg_qty.append(qty)
                  print(item,'is added to your cart')
             else:
                 print('we dont have that much of quantity')
             stop=input('do you want any other item(yes/no): ')
             if stop=='no':
                  break
           else:
              print('out of stock')
              stop=input('do you want to add any other item to your cart(yes/no):')
              if stop=='no':
                break
      elif ch==2:
        while True:
          item=input('which item do you want to remove:')
          if item in customer_veg:
             
             idx=customer_veg.index(item)
             customer_veg.pop(idx)
             veg_qty.pop(idx)
             print('item removed from your cart')
             stop=input('do you want to remove any items from your cart(yes/no):')
             if stop=='no':
                break
          else:
            print('you dont have that item to remove from your cart')
            stop=input('do you want to remove any other item from your cart(yes/no):')
            if stop=='no':
              break
            
      elif ch==3:
        while True:
           item=input('which item do you want to modify:')
           idx=customer_veg.index(item)
       
           ch=input('do you want to modify your quantity(increase/decrease):')
           qty=float(input('how much quantity do you want to modify:'))
           if ch=='increase':
               veg_qty[idx]=veg_qty[idx]+qty
           else:
               veg_qty[idx]=veg_qty[idx]-qty
           stop=input('do you want to modify any item(yes/no):')
           if stop=='no':
             break
      elif ch==4:
        print(f'customer_veg       veg_qty')
        for k,v in zip(customer_veg,veg_qty):
           print(k,'-',v,'kgs')
      elif ch==5:
           if len(customer_veg) != len(veg_qty):
               print("Cart item list and quantity list are not equal. Something went wrong.")
           else:
               for i in range(len(customer_veg)):
                  item = customer_veg[i]
                  idx = veg.index(item)
                  quantity[idx] = quantity[idx] - veg_qty[i]

                  Amount = veg_qty[i] * price[idx]
                  Total_Amount += Amount
                  Profit += Amount - veg_qty[i] * original_price[idx]

                  selling_veg.append(item)
                  sel_veg_price.append(Amount - veg_qty[i] * original_price[idx])

                  if item not in sold_veg:
                    sold_veg.append(item)
                    sold_qty.append(veg_qty[i])
                  else:
                     sol_idx = sold_veg.index(item)
                     sold_qty[sol_idx] += veg_qty[i]

           cust_name = input('enter customer name: ')
           while True:
             cust_number = input('enter customer mobile number: ')
             if cust_number.isdigit()and len(cust_number)==10:
               break
             else:
               print("please enter the correct number")
           customer_name.append(cust_name)
           customer_number.append(cust_number)
           print('pay the bill:', Total_Amount)
           customer_amount.append(Total_Amount)
           
           customer_veg.clear()
           veg_qty.clear()
           Total_Amount = 0

      elif ch==6:
        stop=input('do you want to exit(yes/no):')
        if stop=='yes':
          break