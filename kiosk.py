print(" 맥도날드 키오스크")

mclunch={'맥스파이시 상하이세트':6500,'빅맥세트':6000}
side={'감자튀김':2000,'코울슬로':2000,'치즈스틱':2000}
coffee={'아아':1500,'카페라떼':1500}
desert={'애플파이':2000,'맥플러리':3000}
drink={'콜라':1500,'오렌지주스':1500}
happymeal={'해피밀치즈버거세트':5000}
burger={'1955버거':5000,'더블쿼터파운더버거':6000,'빅맥':4500,'비프치즈버거':5500,'맥스파이시상하이버거':5000,'맥치킨버거':4000,'맥치킨모짜버거':5000,'불고기버거':3700,'더블불고기버거':4500,'슈슈버거':4500,'슈비버거':4500}
beefburger={'1955버거':5000,'더블쿼터파운더버거':6000,'빅맥':4500,'비프치즈버거':5500}
chikenburger={'맥스파이시상하이버거':5000,'맥치킨버거':4000,'맥치킨모짜버거':5000}
otherburger={'불고기버거':3700,'더블불고기버거':4500,'슈슈버거':4500,'슈비버거':4500}
bag=[]
totalprice=0
totalprice1=totalprice
totalprice2=totalprice1


while True:
    order=input('1.주문하기')
    if order=='1':
        sel=input("1.매장 2.포장 3.처음으로")
        if sel=='1' or '2':
            key1=True
            while key1:#step1
                print(bag,totalprice)
                mainmenu=input('1.맥런치 2.버거 3.사이드 4.커피 5.디저트 6.음료 7.해피밀 8.처음으로 9.장바구니')
                
                if mainmenu=='1':
                    mlunch=input('1.맥스파이시 상하이세트 2. 빅맥세트')
                    if mlunch=='1':
                        pass
                    elif mlunch=='2':
                        pass
                
                elif mainmenu=='2':
                    print(bag,totalprice)
                    burgermenu=input('1.전체 2.비프버거 3.치킨버거 4.그외')
                   
                    key2=True
                    while key2: #step2
                        if burgermenu=='1':
                            count=0 #버거의 번호를 매기기위해서 count 사용
                            m="" #문자열과 문자열을 더했을때 한문장으로 만들기 위해서 사용 
                            for i in burger: 
                                count+=1
                                m+=f"{count}.{i} " #m에 번호와 burger의 key만 뽑아서 한문장으로 나열
                                
                            a=input(m) #m에 있는 제품에 해당되는 숫자를 입력했을때
                            if int(a) >len(burger): #int는 문자열을 숫자로 바꾸는것 / len는 범위안에 있는 숫자를 입력했는지 확인하기 위해 사용
                                print("out of range") #범위 밖에 벗어난 숫자를 적었을때 
                                continue
                            else:
                               #숫자를 입력했을때 숫자의 짝에 맞는 버거 찾기
                                print(list(burger.keys())[int(a)-1])#name
                                
                                print(burger[list(burger.keys())[int(a)-1]]) #버거의 딕서너리에서 keys값들을 리스트로 변환하고 리스트는 0부터 세기때문에 기존숫자보다 -1했을때의 value값을 찾기위함 =>price
                                while True:

                                    set=input('1.단품 2.세트 3.취소 4.처음으로')
                                    
                                    key2=False

                                    while True:
                                        print('@@@@@@@@@@@@@@@@@@@@@@@@')
                                        if set=='1':
                                        

                                            bag.append(list(burger.keys())[int(a)-1])
                                            totalprice+=burger[list(burger.keys())[int(a)-1]]
                                            print(bag,totalprice)
                                        
                                        

                                        elif set=="2":
                                            size=input('1.일반세트 2. 라지세트 3.이전 4.취소 5.처음으로')
                                            if size=='1' or '2':
                                                print('!!!!!!!!!!')    
                                                count1=0
                                                n=""

                                                bag.append(list(burger.keys())[int(a)-1])
                                                print(bag,totalprice)

                                                
                                                s=list(side.keys())[:2]

                                    
                                                print(list(side.keys())[:2])
                                                n+=f"{count1},{s} "
                                                b=input(n)
                                                if int(b)>len(s):
                                                    print('out of range')
                                                else:
                                                    print(s[int(b)-1])
                                                    print(side[s[int(b)-1]])
                                                    bag.append(s[int(b)-1])
                                                    totalprice1+=side[s[int(b)-1]]
                                                    print(bag,totalprice)

                                                dd=input('1.음료 3.이전 4.취소 5.처음으로')
                                                key4=False #elif dd=='4

                                                
                                            
                                                if dd=='1':
                                                    o=""
                                                    count2=0
                                                    

                                                    for ii in drink:
                                                        count2+=1
                                                        coke=list(drink.keys())
                                                        o+=f"{count2},{ii} "
                                                    c=input(o) 
                                                    if int(c)>len(coke):
                                                    
                                                        print('out of range')
                                                        continue
                                                    else:
                                                        print(list(drink.keys()))
                                                        print(drink[coke[int(b)-1]])
                                                    
                                                        bag.append(list(drink.keys()))
                                                
                                                        totalprice+=burger[list(burger.keys())[int(a)-1]]+side[s[int(b)-1]]+drink[coke[int(b)-1]]
                                                




                                                    f=input('1.수량변경 2.취소 3.장바구니 4.처음으로')
                                                    key3=False
                                                    if f=='1':
                                                        pass

                                                    elif f=='2':
                                                        break
                                                    elif f=='3':
                                                        print(bag,totalprice)
                                                    elif f=='4':
                                                        
                                                        continue


                                               
                                                    
                                            
                                            elif dd=='3':
                                                print("3333333")
                                                break
                                            elif dd=='4':
                                                break
                                               
                                            
                                        
                                            elif dd=='5':
                                                pass #처음으로는 주문하기로 돌아가기
                                
        
                                                
                                                
                                
                                            

                                    
                                    
                                        elif set=='3':
                                            break
                                        elif set=='4':
                                            continue
                                            
                                                     
                            
                       
                            

                    
                        
                        elif burgermenu=='2':
                            meatburger=input('1.1955버거 2.더블쿼터파운더버거 3. 빅맥 4. 비프치즈버거')
                            count3=0 
                            r="" 
                            for h in beefburger: 
                             count3+=1
                             r+=f"{count3}.{h} " 
                                
                             s=input(r) 
                            if int(s) >len(beefburger): 
                                 print("out of range") 
                                    
                            else:
                                print(list(beefburger.keys())[int(s)-1])
                                print(beefburger[list(beefburger.keys())[int(s)-1]])
                                bag.append(list(beefburger.keys())[int(s)-1])
                                print(bag,totalprice) 
                            
                        elif burgermenu=='3':
                            chickenburger=input('1. 맥스파이시상하이버거 2.맥치킨버거 3. 맥치킨모짜렐라버거')
                            count4=0 
                            u="" 
                            for y in chickenburger: 
                             count4+=1
                             u+=f"{count4}.{y} " 
                                
                             w=input(u) 
                            if int(w) >len(chickenburger):
                                 print("out of range") 
                                    
                            else:
                                print(list(chickenburger.keys())[int(w)-1])
                                print(chickenburger[list(chickenburger.keys())[int(w)-1]])
                                bag.append(list(chikenburger.keys())[int(w)-1])
                                print(bag,totalprice)

                        elif burgermenu=='4':
                            bg=input('1.불고기버거 2.슈비버거 3.슈슈버거')
                       

                elif mainmenu=='3':
                    pass
                elif mainmenu=='4':
                    pass
                elif mainmenu=='5':
                    pass
                elif mainmenu=='6':
                    pass
                elif mainmenu=='7':
                    pass
                elif mainmenu=='8':
                    break
                elif mainmenu=='9':
                    pass
        
            
        elif sel=='3':
            continue
