public class Twin {
  public static void main(String[] args) {
      
      String s1 = " Vaa Pulla";
      String s2 = " Vaa pulla";
      System.out.println("Output of Twin: " + twin(s1,s2));
      System.out.println("Output of Proptwin: "+ proptwin(s1,s2));
  }
  
  private static boolean twin ( String s1, String s2) {
      
      return s1.equalsIgnoreCase(s2);
      // or we can use return s1.equals(s2); but this wont be reilable as it will consider case senitivity;
      
      
  }
  
  private static boolean proptwin (String s1, String s2) {
      
      if (s1.length()!=s2.length()) {
          return false;
      }
      
      for (int i=0;i<=s1.length();i++) {
          if(s1.charAt(i)!=s2.charAt(i)) {
              return false;
          }
      }
      return true;
  }
}

// The twin method checks if two strings are equal, ignoring case differences, using the equalsIgnoreCase() method.
// The proptwin method checks if two strings are equal, considering case differences, by comparing their 
// lengths and then iterating through each character of the strings to check for equality. 
// If any character differs, it returns false; otherwise, it returns true if all characters match.