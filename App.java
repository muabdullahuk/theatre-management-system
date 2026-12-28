import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Private reconstruction of the two-row coursework exercise. Java 17+. */
public class App {
    private final boolean[][] seats = {new boolean[12], new boolean[16]};
    private final List<String> shows = new ArrayList<>();
    private final List<String> users = new ArrayList<>();
    private final Scanner in = new Scanner(System.in);

    private String ask(String question) {
        System.out.print(question + " ");
        if (!in.hasNextLine()) throw new NoSuchElementException();
        return in.nextLine().strip();
    }

    private int number(String label, int low, int high) {
        while (true) {
            String raw = ask(label);
            try {
                int value = Integer.parseInt(raw);
                if (value >= low && value <= high) return value;
            } catch (NumberFormatException ignored) {
                // All invalid input follows the same recovery path.
            }
            System.out.printf("Enter a whole number from %d to %d.%n", low, high);
        }
    }

    private void book() {
        int row = number("Row:", 1, seats.length) - 1;
        int seat = number("Seat:", 1, seats[row].length) - 1;
        if (seats[row][seat]) {
            System.out.println("Seat already taken.");
            return;
        }
        seats[row][seat] = true;
        System.out.println("Purchase successful.");
        display();
    }

    private String map() {
        var result = new StringBuilder();
        for (int i = 0; i < seats.length; i++) {
            result.append("Row ").append(i + 1).append(": ");
            for (boolean booked : seats[i]) result.append(booked ? "[X]" : "[O]");
            result.append("\n");
        }
        return result.toString();
    }

    private void display() {
        System.out.println("[O] Available    [X] Booked");
        System.out.print(map());
    }

    private void add(List<String> names, String prompt) {
        String name = ask(prompt);
        if (name.isBlank()) System.out.println("Name required.");
        else names.add(name);
    }

    private void save() {
        try {
            Path file = Files.createTempFile(Path.of("."), "seating-", ".txt");
            Files.writeString(file, "Shows: " + shows + "\nUsers: " + users + "\n" + map());
            System.out.println("Saved " + file);
        } catch (IOException e) {
            System.out.println("Save failed: " + e.getMessage());
        }
    }

    private void run() {
        while (true) {
            switch (number("1 Book | 2 View | 3 Add show | 4 Add user | 5 Save | 0 Quit", 0, 5)) {
                case 0 -> { return; }
                case 1 -> book();
                case 2 -> display();
                case 3 -> add(shows, "Show:");
                case 4 -> add(users, "User:");
                case 5 -> save();
            }
        }
    }

    public static void main(String[] args) {
        try { new App().run(); }
        catch (NoSuchElementException eof) { System.out.println("Session ended."); }
    }
}
