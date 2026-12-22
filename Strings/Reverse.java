

public class Reverse {
  public static void main(String[] args) {
    String s1 = "Vanakkam";
    StringBuilder s2 = new StringBuilder(s1);

    System.out.println(s2.reverse());
    rev(s1);
  }
  
  private static void rev(String arg) {
      
      StringBuilder arg2 = new StringBuilder();
      for (int i=arg.length()-1;i>=0;i--) {
          
          arg2.append(arg.charAt(i));
          
      }
      System.out.println(arg2);
  }
}
//main has two methods to reverse a string. The first method uses the built-in reverse()
//  method of the StringBuilder class, while the second method uses a for loop to iterate 
// through the characters of the string in reverse order and appends them to a new StringBuilder object. 
// Both methods print the reversed string to the console.