class ITEM_MANAGER:
    
    def __init__(self):
        
       self.list_manager = []
        
       self.item_input = ""
        
       self.item_remove = ""
        
       self.quantity = 0                
               
        
    def Item_Input(self):
        
        item_input = (input("Enter Item To Store:"))        
                              
        quantity = int(input("Enter Item Quantity:"))   
                          
        self.list_manager.append((item_input,quantity))                   
                                               
        print(f"Added -> ({item_input}) | ×{quantity}")        
                        
        
    def Remove_Item(self):
        
                   
           item_remove = input("Enter Item Name To Erase:")
        
           for loop, (value,quantity) in enumerate(self.list_manager):
               
               if value == item_remove:
                   
                   self.list_manager.pop(loop)    
                   
                   print(f"Remove Item -> ({value})")                     
                   
                   return 
                   
           print("Item Not Found!!")                                                         
            
            
    def Show_Item(self):
        
        for items,quantity in self.list_manager:
            
            print(f"Item -> ({items}) | Quantity -> ({quantity})")
        
    
    def Write_Item_To_File(self):
        
        with open("item.txt","w") as item:
            
            for  value,quantity in self.list_manager:
                
                item.write(f"{value},{quantity}\n")
            
            
    def Read_Item_From_File(self):
        
        with open("item.txt","r") as item:
            
            for line in item:
                
                value,quantity = line.strip().split(",")
                
                print(f"Item -> ({value}) | Quantity -> ({quantity})")
                
                
items = ITEM_MANAGER()

print("1:ADD ITEM!!")
print("2:REMOVE ITEM!!")
print("3:DISPLAY ITEM!!")
print("4:WRITE_ITEM_TO_FILE!!")
print("5:READ_ITEM_FROM_FILE!!")
print("6:EXIT!!")

while True:
    
    try:
        
        choice = int(input("Enter Choice Of Action:"))
        
    except ValueError:
        
        print("Error -> Number Only (1 to 4)!!")
        
        continue
        
        
    match (choice):
     
      case 1 : items.Item_Input()
      
      case 2 : items.Remove_Item()
      
      case 3 : items.Show_Item()
      
      case 4 : items.Write_Item_To_File()
      
      case 5 : items.Read_Item_From_File()
      
      case 6 : break
      
      case _: print("Error -> Invalid Value Input!!")
                                
                                 
       
