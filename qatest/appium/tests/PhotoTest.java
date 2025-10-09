import com.google.common.collect.ImmutableMap;
import io.appium.java_client.AppiumBy;
import io.appium.java_client.android.AndroidDriver;
import io.appium.java_client.android.options.UiAutomator2Options;
import org.junit.jupiter.api.*;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

import java.net.MalformedURLException;
import java.net.URI;
import java.net.URISyntaxException;
import java.time.Duration;
import java.util.List;

public class PhotoTest {
    public static AndroidDriver driver;

    @BeforeAll
    public static void setUp() throws MalformedURLException, URISyntaxException, MalformedURLException {
        UiAutomator2Options options = new UiAutomator2Options();
        options.setPlatformName("Android");
        options.setAutomationName("UiAutomator2");
        options.setDeviceName("emulator-5554");
        options.setAppPackage("com.google.android.apps.nexuslauncher");
        options.setAppActivity(".NexusLauncherActivity");
        options.noReset();

        driver = new AndroidDriver(new URI("http://127.0.0.1:4723/").toURL(), options);
    }

    @Test
    public void testTakeAndDeleteAPhoto() {
        WebDriverWait wait = new WebDriverWait(driver, Duration.ofSeconds(10));

        // Take a photo
        driver.executeScript("mobile: startActivity", ImmutableMap.of("intent", "com.android.camera2/com.android.camera.CameraLauncher"));

        WebElement cameraCaptureButton = wait.until(ExpectedConditions.visibilityOfElementLocated(AppiumBy.id("com.android.camera2:id/bottombar_capture")));
        cameraCaptureButton.click();

        // View a photo
        driver.executeScript("mobile: startActivity", ImmutableMap.of("intent", "com.google.android.apps.photos/.home.HomeActivity"));

        WebElement negativeButton = wait.until(ExpectedConditions.visibilityOfElementLocated(AppiumBy.id("com.google.android.apps.photos:id/negative_button")));
        negativeButton.click();

        List<WebElement> pictureList = wait.until(ExpectedConditions.visibilityOfAllElementsLocatedBy(AppiumBy.className("android.widget.ImageView")));
        pictureList.getFirst().click();

        // Delete a photo
        WebElement trashButton = wait.until(ExpectedConditions.visibilityOfElementLocated(AppiumBy.accessibilityId("Trash")));
        trashButton.click();

        WebElement moveToTrashButton = wait.until(ExpectedConditions.visibilityOfElementLocated(AppiumBy.id("com.google.android.apps.photos:id/move_to_trash")));
        moveToTrashButton.click();

        // Close apps
        driver.terminateApp("com.android.camera2");
        driver.terminateApp("com.google.android.apps.photos");
    }

    @AfterAll
    public static void tearDown() {
        if (driver != null) {
            driver.quit();
        }
    }
}
