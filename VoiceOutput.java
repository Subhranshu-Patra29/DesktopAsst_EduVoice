import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.OutputStreamWriter;
import java.io.PrintWriter;

public class VoiceOutput {
    public static void main(String[] args) {
        try {
            // Define the Python command and the path to your script
            String pythonCommand = "python"; // Use "python" or "python3" depending on your environment
            String scriptPath = "D:\\Projects\\Desktop_Assistant\\voice_op.py";

            // Prompt to be sent to Python script
            BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
            System.out.print("Enter prompt: ");
            String prompt = br.readLine();

            // Create the process builder to run the Python script
            ProcessBuilder processBuilder = new ProcessBuilder(pythonCommand, scriptPath);
            processBuilder.environment().put("PYTHONIOENCODING", "utf-8");
            processBuilder.redirectErrorStream(true);
            Process process = processBuilder.start();

            // Send the prompt to the Python script
            PrintWriter writer = new PrintWriter(new OutputStreamWriter(process.getOutputStream(), "UTF-8"), true);
            writer.println(prompt); // Pass the text to be spoken
            writer.close();

            // Wait for the process to finish
            int exitCode = process.waitFor();
            if (exitCode == 0) {
                System.out.println("Python script executed successfully.");
            } else {
                System.out.println("Python script execution failed. Exit code: " + exitCode);
            }

        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}
