def input_matrix(name):
    rows=int(input(f"enter the no of rows"))
    cols=int(input(f"enter the no of cols"))
    print("enter the elements ")
    mtarix=[]
    for i in range(rows):
        while True:
            row_input=input(f"row{i+1}:").strip().split()
            if len(row_input)!=cols:
                print(f"please enter {cols} values")
                continue
            try:
                row=list(map(float,row_input))
                matrix.append(row)
                break
            except ValueError:
                print("please enter valid numbers")
    return matrix
def add(a,b):
    return [[a[i][j]+b[i][j] for j in range(len(a[0]))]for i in range (len(a))]
def sub(a,b):
    return [[a[i][j]-b[i][j] for j in range(len(a[0]))]for i in range (len(a))]
def mul(a,b):
    result=[]
    for i in range(len(a)):
        row=[]
        for j in range(len(b[0])):
            val=sum(a[i][k]*b[k][j] for k in range(len(b)))
            row.append(val)
        result.append(row)
    return result
def div(a,b):
    result=[]
    for i in range(len(a)):
        row=[]
        for j in range(len(a[0])):
            if b[i][j]!=0:
                row.append(a[i][j]/b[i][j])
            else:
                row.append(float('inf'))
        result.append(row)
    return result
def print(matrix,name="result"):
    print(f"\n{name}")
    for row in matrix:
        print("",join(f"{val:.2f}" for val in row))
def main():
    print("matrix operations")
    a=input_matrix("matrix a")
    b=input_matrix("matrix b")
    if len(a)==len(b) and len(a[0])==len(b[0]):
       print(add(a,b),"add(a+b)")
       print(sub(a,b),"sub(a-b)")
       print(div(a,b),"div(a/b)")
    else:
        print("\n")
    if len(a[0])==len(b):
        print(mul(a,b),"mul(a*b)")
    else:
        print("\n matrix mul not possible")
if __name__=="__main__":
    main()
       
                    
                                
