/*
* Copyright 2020 elementary, Inc. (https://elementary.io)
*
* This program is free software; you can redistribute it and/or
* modify it under the terms of the GNU Lesser General Public
* License version 3, as published by the Free Software Foundation.
*
* This program is distributed in the hope that it will be useful,
* but WITHOUT ANY WARRANTY; without even the implied warranty of
* MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
* General Public License for more details.
*
* You should have received a copy of the GNU Lesser General Public
* License along with this program; if not, write to the
* Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor,
* Boston, MA 02110-1301 USA
*/

public class Terminal.Themes {
    // The desktop theme's dark palette. "Dark" in the settings.
    public const string DARK = "dark";
    // The desktop theme's light palette, used only when following the system style. The settings' own light choice is
    // Solarized Light.
    public const string THEME_LIGHT = "theme-light";
    public const string HIGH_CONTRAST = "high-contrast";
    public const string LIGHT = "solarized-light";
    public const string CUSTOM = "custom";
    public const int PALETTE_SIZE = 19;

    static construct {
        Application.settings.changed["theme"].connect (() => {
            switch (Application.settings.get_string ("theme")) {
                case (HIGH_CONTRAST):
                    Application.settings.set_boolean ("prefer-dark-style", false);
                    break;
                case (LIGHT):
                    Application.settings.set_boolean ("prefer-dark-style", false);
                    break;
                case (DARK):
                    Application.settings.set_boolean ("prefer-dark-style", true);
                    break;
            }
        });
    }

    // format is color01:color02:...:color16:background:foreground:cursor
    public static Gdk.RGBA[] get_rgba_palette (string theme) {
        var string_palette = get_string_palette (theme);
        bool settings_valid = string_palette.length == PALETTE_SIZE;

        var rgba_palette = new Gdk.RGBA[PALETTE_SIZE];
        for (int i = 0; i < PALETTE_SIZE; i++) {
            var new_color = Gdk.RGBA ();
            // If custom palette invalid use a fallback one
            if (!new_color.parse (string_palette[i])) {
                critical ("Color %i '%s' is not valid - replacing with default", i, string_palette[i]);
                settings_valid = false;

                var fallback_palette = get_string_palette (
                    Application.settings.get_boolean ("prefer-dark-style") ? DARK : THEME_LIGHT
                );
                string_palette[i] = fallback_palette[i];
                new_color.parse (fallback_palette[i]);
            }

            rgba_palette[i] = new_color;
        }

        if (!settings_valid) {
            /* Remove invalid colors from setting */
            Application.settings.set_string ("palette", string.joinv (":", string_palette));
        }

        return rgba_palette;
    }

    private static string[] get_string_palette (string theme) {
        var string_palette = new string[PALETTE_SIZE];
        switch (theme) {
            case (HIGH_CONTRAST):
                string_palette = {
                    "#073642", "#dc322f", "#859900", "#b58900", "#268bd2", "#d33682", "#2aa198", "#eee8d5",
                    "#002b36", "#dc322f", "#586e75", "#657b83", "#839496", "#6c71c4", "#93a1a1", "#fdf6e3",
                    "#ffffff", "#333333", "#839496"
                };
                break;
            case (LIGHT):
                string_palette = {
                    "#073642", "#dc322f", "#859900", "#b58900", "#268bd2", "#d33682", "#2aa198", "#eee8d5",
                    "#002b36", "#dc322f", "#586e75", "#657b83", "#839496", "#6c71c4", "#93a1a1", "#fdf6e3",
                    "#FDF6E3", "#586e75", "#839496"
                };
                break;
            case (DARK):
                string_palette = get_desktop_palette (Marble.DesktopTheme.get_default ().name, true);
                break;
            case (THEME_LIGHT):
                string_palette = get_desktop_palette (Marble.DesktopTheme.get_default ().name, false);
                break;
            case (CUSTOM):
                string_palette = Application.settings.get_string ("palette").split (":");
                string_palette += Application.settings.get_string ("background");
                string_palette += Application.settings.get_string ("foreground");
                string_palette += Application.settings.get_string ("cursor-color");
                break;
        }

        return string_palette;
    }

    /**
     * The colours that go with a desktop theme: Tokyo Night (and its day version) under Tokyo, and the colours of
     * Watson's own surfaces under Watson and Stained Glass. Every colour that is read as text on the background has a
     * contrast of 4.5:1 or more; the first (black) is there to be a background.
     */
    public static string[] get_desktop_palette (string desktop_theme, bool dark) {
        if (desktop_theme == Marble.DesktopTheme.TOKYO) {
            if (dark) {
                return {
                    "#15161e", "#f7768e", "#9ece6a", "#e0af68", "#7aa2f7", "#bb9af7", "#7dcfff", "#a9b1d6",
                    "#7982ab", "#ff899d", "#9fe044", "#faba4a", "#8db0ff", "#c7a9ff", "#a4daff", "#c0caf5",
                    "#1a1b26", "#c0caf5", "#c0caf5"
                };
            }
            return {
                    "#c4c8da", "#b53737", "#516b34", "#7b5f36", "#2562b9", "#7847bd", "#006c91", "#4c5478",
                    "#5b6288", "#c6005f", "#4a662e", "#955000", "#2562b8", "#812eee", "#006580", "#343b58",
                    "#e1e2e7", "#343b58", "#343b58"
            };
        }

        if (dark) {
            return {
                    "#1a1a1a", "#f07171", "#9bdb4d", "#ffe16b", "#64baff", "#cd9ef7", "#28bca3", "#d4d4d4",
                    "#9399a0", "#ff8c82", "#d1ff82", "#fff394", "#8cd5ff", "#e4c6fa", "#89ffdd", "#fafafa",
                    "#303030", "#d4d4d4", "#d4d4d4"
            };
        }
        return {
                    "#d4d4d4", "#c6262e", "#3a7a10", "#8a5a00", "#0d52bf", "#7239b3", "#007367", "#5a5e64",
                    "#6f737a", "#a10705", "#2f6b00", "#7a4f00", "#0a47a8", "#5c2d91", "#005e54", "#333333",
                    "#fafafa", "#333333", "#333333"
        };
    }
}
