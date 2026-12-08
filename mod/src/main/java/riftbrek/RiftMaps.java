package riftbrek;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonParser;
import com.mojang.brigadier.arguments.StringArgumentType;
import com.mojang.brigadier.builder.LiteralArgumentBuilder;
import net.minecraft.ChatFormatting;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.commands.Commands;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.MapItem;
import net.minecraft.world.level.material.MapColor;
import net.minecraft.world.level.saveddata.maps.MapItemSavedData;

import javax.imageio.ImageIO;
import java.awt.image.BufferedImage;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;

/** /riftmap <id|all|list>: hands out locked map items painted from the bundled city pictures (no terrain scanning, works anywhere). */
public final class RiftMaps {
    private record Entry(String id, String title, int cx, int cz) {}
    private static final List<Entry> ENTRIES = new ArrayList<>();
    private static int[] palR, palG, palB; private static int[] palId;

    private static void init() {
        if (!ENTRIES.isEmpty()) return;
        try (InputStream in = RiftMaps.class.getResourceAsStream("/riftbrek_maps/maps.json")) {
            JsonArray arr = JsonParser.parseReader(new InputStreamReader(in, StandardCharsets.UTF_8)).getAsJsonArray();
            for (JsonElement e : arr) { var o = e.getAsJsonObject(); ENTRIES.add(new Entry(o.get("id").getAsString(), o.get("title").getAsString(), o.get("cx").getAsInt(), o.get("cz").getAsInt())); }
        } catch (Exception ex) { RiftBrek.LOG.error("maps.json missing", ex); }
        List<int[]> p = new ArrayList<>();
        for (int id = 4; id < 248; id++) {
            int c = MapColor.getColorFromPackedId(id);                      // ABGR
            p.add(new int[]{c & 255, (c >> 8) & 255, (c >> 16) & 255, id});
        }
        palR = new int[p.size()]; palG = new int[p.size()]; palB = new int[p.size()]; palId = new int[p.size()];
        for (int i = 0; i < p.size(); i++) { palR[i] = p.get(i)[0]; palG[i] = p.get(i)[1]; palB[i] = p.get(i)[2]; palId[i] = p.get(i)[3]; }
    }

    private static byte nearest(int rgb) {
        int r = (rgb >> 16) & 255, g = (rgb >> 8) & 255, b = rgb & 255, best = 0, bd = Integer.MAX_VALUE;
        for (int i = 0; i < palId.length; i++) {
            int dr = r - palR[i], dg = g - palG[i], db = b - palB[i];
            int d = 3 * dr * dr + 4 * dg * dg + 2 * db * db;
            if (d < bd) { bd = d; best = i; }
        }
        return (byte) palId[best];
    }

    private static boolean give(CommandSourceStack src, ServerPlayer pl, Entry e) {
        try (InputStream in = RiftMaps.class.getResourceAsStream("/riftbrek_maps/" + e.id() + ".png")) {
            BufferedImage img = ImageIO.read(in);
            ServerLevel lvl = src.getLevel();
            ItemStack st = MapItem.create(lvl, e.cx(), e.cz(), (byte) 3, false, false);
            MapItemSavedData d = MapItem.getSavedData(st, lvl);
            for (int y = 0; y < 128; y++) for (int x = 0; x < 128; x++) d.colors[x + y * 128] = nearest(img.getRGB(x, y));
            d.setDirty();
            MapItemSavedData lk = d.locked();
            net.minecraft.world.level.saveddata.maps.MapId nid = lvl.getFreeMapId();
            lvl.setMapData(nid, lk);
            st.set(net.minecraft.core.component.DataComponents.MAP_ID, nid);
            st.set(net.minecraft.core.component.DataComponents.CUSTOM_NAME, Component.literal("RIFTBREK MAP - " + e.title()).withStyle(ChatFormatting.LIGHT_PURPLE));
            if (!pl.getInventory().add(st)) pl.drop(st, false);
            return true;
        } catch (Exception ex) { RiftBrek.LOG.error("map " + e.id(), ex); return false; }
    }

    public static LiteralArgumentBuilder<CommandSourceStack> command(String name) {
        return Commands.literal(name)
            .executes(ctx -> list(ctx.getSource()))
            .then(Commands.literal("list").executes(ctx -> list(ctx.getSource())))
            .then(Commands.argument("map", StringArgumentType.word()).suggests((c, b) -> { init(); ENTRIES.forEach(e -> b.suggest(e.id())); b.suggest("all"); return b.buildFuture(); })
                .executes(ctx -> run(ctx.getSource(), StringArgumentType.getString(ctx, "map").toLowerCase())));
    }

    private static int list(CommandSourceStack s) {
        init();
        s.sendSuccess(() -> Component.literal("[RIFTBREK] /riftmap all  or  /riftmap <" + String.join("|", ENTRIES.stream().map(Entry::id).toList()) + ">").withStyle(ChatFormatting.LIGHT_PURPLE), false);
        return ENTRIES.size();
    }

    private static int run(CommandSourceStack s, String id) {
        init();
        ServerPlayer pl;
        try { pl = s.getPlayerOrException(); } catch (Exception ex) { s.sendFailure(Component.literal("run it as a player")); return 0; }
        int n = 0;
        for (Entry e : ENTRIES) if (id.equals("all") || id.equals(e.id())) { if (give(s, pl, e)) n++; }
        if (n == 0) { s.sendFailure(Component.literal("unknown map '" + id + "' - try /riftmap list")); return 0; }
        final int fn = n;
        s.sendSuccess(() -> Component.literal("[RIFTBREK] " + fn + " map(s) added to your inventory.").withStyle(ChatFormatting.GREEN), false);
        return n;
    }
}
