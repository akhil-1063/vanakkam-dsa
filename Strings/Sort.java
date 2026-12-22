import java.util.Arrays;

public class Sort {
  public static void main(String[] args) {
      String s1="cabfed";
      System.out.println(inBuiltSort(s1));
      System.out.println(bubbleSort(s1));
  }
  
  private static String inBuiltSort (String s1) {
      
      char[] chars = s1.toCharArray();
      Arrays.sort(chars);
      String result = new String(chars);
      return result;
  }
  
  private static String bubbleSort (String s1) {
      
      char[] chars =s1.toCharArray();
      
      for (int i=0 ;i<=chars.length-1;i++) {
          for (int j=i ;j<=chars.length-2;j++) {
              
              if(chars[j] < chars[j]) {
                  char temp = chars[j];
                  chars[j] = chars[i];
                  chars[i] = temp;
              }
          }
      }
      
      String result = new String(chars);
      return result;
      
  }
}

// The inBuiltSort method sorts the characters of a string using the built-in Arrays.sort() method, 
// while the bubbleSort method implements the bubble sort algorithm to sort the characters of a string manually.
//  Both methods return the sorted string.