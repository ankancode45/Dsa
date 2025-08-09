import java.util.Scanner;

class ApplyStack
{
	public static void main(String ...args)
	{
		int choice ,X;
		Scanner sc=new Scanner(System.in);
		StackArray st=new StackArray(8);
		while(true)
		{
			System.out.println("1> Push an element. ");
			System.out.println("2> Pop an element. ");
			System.out.println("3> Display the Top element. ");
			System.out.println("4> Dispaly  all element. ");
			System.out.println("5> Dispaly the Size of the Stack. ");
			System.out.println("6> Quit.\n\n ");
			System.out.println("Enter your Choice\n");
			choice=sc.nextInt();
			
			if (choice==6)
				break;
			
			switch(choice)
			{
				case 1:
				System.out.println("Enter the element to be pushed....");
				X=sc.nextInt();
				st.push(X);
				break;
				
				
				case 2:
				X=st.pop();
				System.out.println("Popped element is...."+X);
				break;
				
				case 3:
				st.peek();
				System.out.println("Element at the Top is ...."+st.peek());
				break;
				
				case 4:
				st.display();
				break;
				
				case 5:
				System.out.println("Size of the Stack is "+st.size());
				break;
				
				default:
				
				System.out.println("wrong Choice!!!!");
		}
		System.out.println("----------");
		
	}
	sc.close();
   }
   
   
}