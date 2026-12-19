package ca.marko.tb371fcsetup;

import android.app.Activity;
import android.os.Bundle;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import java.io.BufferedReader;
import java.io.File;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.io.InputStreamReader;

public class MainActivity extends Activity {
    private TextView log;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(48, 48, 48, 48);

        TextView title = new TextView(this);
        title.setText("TB371FC Exact Setup\n\nReproduces Marko's verified Dec 19, 2026 system state:\n"
            + "- Removes 102 ZUI/Lenovo/Google bloat packages (reversible)\n"
            + "- Disables 6 factory leftovers\n"
            + "- Settings: 0.5x animations, scanning off, 120 Hz, battery-saving location\n"
            + "- Background restrictions for 14 apps\n"
            + "- 92,030-host blocklist (systemless)\n"
            + "- Network block for ZUI launchers/camera + tools\n"
            + "- Win Key, Taskbar Search, Hide LeCloud LSPosed modules\n"
            + "- Magisk debloat enforcement module\n\n"
            + "REQUIRES: TB371FC, unlocked bootloader, Magisk root, LSPosed.\n"
            + "A backup of your current state is saved first.\n");
        title.setTextSize(16);
        root.addView(title);

        Button apply = new Button(this);
        apply.setText("APPLY EXACT SETUP");
        apply.setOnClickListener(v -> runSetup());
        root.addView(apply);

        log = new TextView(this);
        log.setTextSize(13);
        ScrollView sv = new ScrollView(this);
        sv.addView(log);
        root.addView(sv);
        setContentView(root);
    }

    private void append(String s) {
        runOnUiThread(() -> log.append(s + "\n"));
    }

    private void runSetup() {
        new Thread(() -> {
            try {
                File dir = new File(getFilesDir(), "assets");
                dir.mkdirs();
                String[] names = getAssets().list("");
                for (String name : names) {
                    File out = new File(dir, name);
                    try (InputStream in = getAssets().open(name);
                         FileOutputStream fos = new FileOutputStream(out)) {
                        byte[] buf = new byte[65536];
                        int n;
                        while ((n = in.read(buf)) > 0) fos.write(buf, 0, n);
                    }
                }
                append("Assets extracted. Requesting root...");
                Process p = Runtime.getRuntime().exec(new String[]{
                    "su", "-c", "sh " + dir.getAbsolutePath() + "/apply.sh " + dir.getAbsolutePath()});
                BufferedReader r = new BufferedReader(new InputStreamReader(p.getInputStream()));
                BufferedReader e = new BufferedReader(new InputStreamReader(p.getErrorStream()));
                String line;
                while ((line = r.readLine()) != null) append(line);
                while ((line = e.readLine()) != null) append("[err] " + line);
                append("Exit code: " + p.waitFor());
            } catch (Exception ex) {
                append("ERROR: " + ex);
            }
        }).start();
    }
}
