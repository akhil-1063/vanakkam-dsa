public class  Concat {
  public static void main(String[] args) {
      
      String s1= "Hi nigga!!";
      String s2= "How Hv u been my nigga";
      System.out.println(concat(s1,s2));
  }
  
      
      private static String concat ( String s1, String s2) {
          
         StringBuilder s3 = new StringBuilder();
          
         s3.append(s1).append(" ").append(s2);
         String result = new String(s3);
         return result;
          
          
          
      }
}
// Since java strings are immutable , we used string builder to create a buffer and to take leverage of the built in
// string builder methods 