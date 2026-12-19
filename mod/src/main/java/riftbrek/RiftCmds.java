package riftbrek;

import com.mojang.brigadier.arguments.IntegerArgumentType;
import com.mojang.brigadier.arguments.StringArgumentType;
import com.mojang.brigadier.builder.LiteralArgumentBuilder;
import com.mojang.brigadier.builder.RequiredArgumentBuilder;
import com.mojang.brigadier.suggestion.SuggestionProvider;
import net.minecraft.ChatFormatting;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.commands.Commands;
import net.minecraft.commands.arguments.EntityArgument;
import net.minecraft.network.chat.Component;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonParser;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;

/** Every RIFTBREK action as a real slash command (wraps the data-pack functions that ship inside the mod). */
public final class RiftCmds {
    private static final List<String> FACTIONS = List.of("birds", "unstables", "abstracters", "veil", "archivist", "wildcards", "halfbloods", "nexus");
    private static final List<String> RANKS = List.of("visitor", "member", "specialist", "officer", "leader", "royal");

    private static boolean admin(CommandSourceStack s) { return s.permissions().hasPermission(net.minecraft.server.permissions.Permissions.COMMANDS_GAMEMASTER); }

    private static int run(CommandSourceStack s, String cmd) {
        s.getServer().getCommands().performPrefixedCommand(s, cmd);
        return 1;
    }
    private static String q(String v) { return "\"" + v.replace("\\", "\\\\").replace("\"", "\\\"") + "\""; }
    private static String arg(com.mojang.brigadier.context.CommandContext<CommandSourceStack> c, String n) { return StringArgumentType.getString(c, n); }

    private static LiteralArgumentBuilder<CommandSourceStack> fn(String name, String function) {
        return Commands.literal(name).executes(c -> run(c.getSource(), "function riftbrek:" + function));
    }
    /** /rift <name> <player> -> function with {mc:"player"} */
    private static LiteralArgumentBuilder<CommandSourceStack> byPlayer(String name, String function) {
        return Commands.literal(name).then(Commands.argument("player", StringArgumentType.word())
            .executes(c -> run(c.getSource(), "function riftbrek:" + function + " {mc:" + q(arg(c, "player")) + "}")));
    }
    private static LiteralArgumentBuilder<CommandSourceStack> onOff(String name, String on, String off) {
        return Commands.literal(name).then(fn("on", on)).then(fn("off", off));
    }
    private static LiteralArgumentBuilder<CommandSourceStack> trig(String name, int n) {
        return Commands.literal(name).executes(c -> run(c.getSource(), "trigger rb_req set " + n));
    }

    public static void register(com.mojang.brigadier.CommandDispatcher<CommandSourceStack> d) {
        SuggestionProvider<CommandSourceStack> fac = (c, b) -> { FACTIONS.forEach(b::suggest); return b.buildFuture(); };
        SuggestionProvider<CommandSourceStack> rk = (c, b) -> { RANKS.forEach(b::suggest); return b.buildFuture(); };

        // ---------- operator commands ----------
        LiteralArgumentBuilder<CommandSourceStack> rift = Commands.literal("rift").requires(RiftCmds::admin);
        rift.then(Commands.literal("register").then(Commands.argument("player", StringArgumentType.word()).then(Commands.argument("discord", StringArgumentType.word())
            .then(Commands.argument("faction", StringArgumentType.word()).suggests(fac).executes(c -> run(c.getSource(),
                "function riftbrek:admin/register {mc:" + q(arg(c, "player")) + ",discord:" + q(arg(c, "discord")) + ",faction:" + q(arg(c, "faction")) + "}"))))));
        rift.then(byPlayer("leader", "admin/leader")).then(byPlayer("unleader", "admin/unleader")).then(byPlayer("royal", "admin/royal")).then(byPlayer("unroyal", "admin/unroyal"));
        rift.then(byPlayer("revoke", "admin/revoke")).then(byPlayer("revokecredential", "admin/revoke_credential")).then(byPlayer("restore", "admin/restore"));
        rift.then(byPlayer("visitor", "admin/visitor")).then(byPlayer("incident", "admin/incident"));
        rift.then(Commands.literal("rank")
            .then(byPlayer("member", "admin/rank_member"))
            .then(byPlayer("specialist", "admin/rank_specialist"))
            .then(byPlayer("officer", "admin/rank_officer")));
        rift.then(Commands.literal("veil-ledger")
            .then(byPlayer("grant", "admin/veil_reader_grant"))
            .then(byPlayer("revoke", "admin/veil_reader_revoke")));
        rift.then(Commands.literal("whois").then(Commands.argument("id", StringArgumentType.word()).executes(c -> run(c.getSource(), "function riftbrek:admin/whois {id:" + q(arg(c, "id")) + "}"))));
        // ID book for any player: /rift idbook <player> <rank> [discord]
        rift.then(Commands.literal("idbook").then(Commands.argument("player", StringArgumentType.word()).then(Commands.argument("rank", StringArgumentType.word()).suggests(rk)
            .executes(c -> run(c.getSource(), "function riftbrek:id/make {mc:" + q(arg(c, "player")) + ",discord:\"-\",rank:" + q(arg(c, "rank")) + "}"))
            .then(Commands.argument("discord", StringArgumentType.word()).executes(c -> run(c.getSource(),
                "function riftbrek:id/make {mc:" + q(arg(c, "player")) + ",discord:" + q(arg(c, "discord")) + ",rank:" + q(arg(c, "rank")) + "}"))))));
        rift.then(onOff("lockdown", "admin/lockdown_on", "admin/lockdown_off"));
        rift.then(onOff("lava", "privacy/lava_all_on", "privacy/lava_all_off"));
        rift.then(Commands.literal("alarm").then(fn("all", "alarm/all")).then(fn("reset", "alarm/reset")));
        rift.then(Commands.literal("queen").then(fn("on", "admin/queen_on")).then(fn("off", "admin/queen_off"))
            .then(Commands.literal("bind").then(Commands.argument("player", EntityArgument.player()).executes(c -> {
                String name = EntityArgument.getPlayer(c, "player").getGameProfile().name();
                return run(c.getSource(), "function riftbrek:admin/queen_bind {mc:" + q(name) + "}");
            }))));
        LiteralArgumentBuilder<CommandSourceStack> fleet = Commands.literal("fleet").then(fn("on", "admin/fleet_on")).then(fn("off", "admin/fleet_off"))
            .then(fn("forceload", "admin/fleet_forceload")).then(fn("unload", "admin/fleet_forceload_off"));
        fleet.then(Commands.literal("ship").then(Commands.argument("n", IntegerArgumentType.integer(1, 8))
            .then(Commands.literal("on").executes(c -> run(c.getSource(), "function riftbrek:admin/fleet_ship_" + IntegerArgumentType.getInteger(c, "n") + "_on")))
            .then(Commands.literal("off").executes(c -> run(c.getSource(), "function riftbrek:admin/fleet_ship_" + IntegerArgumentType.getInteger(c, "n") + "_off")))));
        rift.then(fleet);
        rift.then(Commands.literal("forceload").executes(c -> run(c.getSource(), "function riftbrek:admin/forceload")).then(Commands.literal("off").executes(c -> run(c.getSource(), "function riftbrek:admin/forceload_off")))
            .then(Commands.literal("mail").executes(c -> run(c.getSource(), "function riftbrek:mail/forceload"))));
        rift.then(fn("board", "admin/board_refresh")).then(fn("recover", "admin/recover")).then(fn("gatetest", "admin/gate_test")).then(fn("resetcooldown", "admin/reset_cooldown"));
        rift.then(fn("setup", "setup/gamerules")).then(fn("teams", "setup/teams"));
        rift.then(Commands.literal("help").executes(c -> help(c.getSource())));
        d.getRoot().getChild("rift");                                    // (the existing origin/city/verify subcommands are merged below by Brigadier)
        d.register(rift);
        d.register(camp());

        // ---------- player commands (everyone) ----------
        d.register(trig("idbook", 1)); d.register(trig("kit", 2)); d.register(trig("roster", 3)); d.register(trig("ledger", 4));
        d.register(trig("mystatus", 5)); d.register(trig("idcheck", 6)); d.register(trig("queenkit", 7)); d.register(trig("riftkits", 9));
        d.register(trig("kit-flame", 11)); d.register(trig("kit-wemmbu", 12)); d.register(trig("kit-theobald", 13)); d.register(trig("kit-parrot", 14)); d.register(trig("kit-manepear", 15)); d.register(trig("kit-spoke", 16));
        d.register(trig("lastannouncement", 45)); d.register(trig("history", 44));
        d.register(Commands.literal("radio")
            .then(Commands.literal("backup").executes(c -> run(c.getSource(), "trigger rb_req set 30")))
            .then(Commands.literal("allclear").executes(c -> run(c.getSource(), "trigger rb_req set 31")))
            .then(Commands.literal("intruder").executes(c -> run(c.getSource(), "trigger rb_req set 32")))
            .then(Commands.literal("meet").executes(c -> run(c.getSource(), "trigger rb_req set 33")))
            .then(Commands.literal("supplies").executes(c -> run(c.getSource(), "trigger rb_req set 34")))
            .then(Commands.literal("heading").executes(c -> run(c.getSource(), "trigger rb_req set 35")))
            .then(Commands.literal("medic").executes(c -> run(c.getSource(), "trigger rb_req set 36")))
            .then(Commands.literal("lockdown").executes(c -> run(c.getSource(), "trigger rb_req set 37"))));
        // book messages: hold a written Book & Quill (text on page 1)
        d.register(Commands.literal("bookmsg")
            .then(Commands.literal("faction").executes(c -> run(c.getSource(), "trigger rb_req set 40")))
            .then(Commands.literal("all").executes(c -> run(c.getSource(), "trigger rb_req set 41")))
            .then(Commands.literal("leaders").executes(c -> run(c.getSource(), "trigger rb_req set 42")))
            .then(Commands.literal("announce").executes(c -> run(c.getSource(), "trigger rb_req set 43"))));
    }

    private record Place(String id, String title, int x, int y, int z) {}
    private static final List<Place> PLACES = new ArrayList<>();

    private static void loadPlaces() {
        if (!PLACES.isEmpty()) return;
        try (var in = RiftCmds.class.getResourceAsStream("/riftbrek_camp.json")) {
            JsonArray arr = JsonParser.parseReader(new InputStreamReader(in, StandardCharsets.UTF_8)).getAsJsonArray();
            for (JsonElement e : arr) { var o = e.getAsJsonObject(); PLACES.add(new Place(o.get("id").getAsString(), o.get("title").getAsString(), o.get("x").getAsInt(), o.get("y").getAsInt(), o.get("z").getAsInt())); }
        } catch (Exception ex) { RiftBrek.LOG.error("riftbrek_camp.json missing", ex); }
    }

    /** /camp = list every place with its coordinates (everyone); /camp <place> = teleport there (operators only: ordinary access is by foot over the bridges) */
    public static LiteralArgumentBuilder<CommandSourceStack> camp() {
        return Commands.literal("camp")
            .executes(c -> campList(c.getSource()))
            .then(Commands.argument("place", StringArgumentType.word()).suggests((c, b) -> { loadPlaces(); PLACES.forEach(p -> b.suggest(p.id())); return b.buildFuture(); })
                .requires(RiftCmds::admin)
                .executes(c -> {
                    loadPlaces();
                    String id = arg(c, "place");
                    for (Place p : PLACES) if (p.id().equals(id)) { run(c.getSource(), "tp @s " + p.x() + " " + p.y() + " " + p.z()); return 1; }
                    c.getSource().sendFailure(Component.literal("unknown place - /camp lists them"));
                    return 0;
                }));
    }

    private static int campList(CommandSourceStack s) {
        loadPlaces();
        s.sendSuccess(() -> Component.literal("[CAMP HALF-BLOOD] walk from the Pipeline south gate down the boulevard; stairs to the F9 hub, 12 bridges to the isles. Operators: /camp <id> teleports.").withStyle(ChatFormatting.LIGHT_PURPLE), false);
        for (Place p : PLACES) s.sendSuccess(() -> Component.literal(String.format("%-14s %d %d %d  %s", p.id(), p.x(), p.y(), p.z(), p.title())).withStyle(ChatFormatting.GRAY), false);
        return PLACES.size();
    }

    private static int help(CommandSourceStack s) {
        String[] lines = {
            "/rift register <player> <discord> <faction>   /rift leader|unleader|royal|unroyal|revoke|restore|visitor|incident <player>",
            "/rift idbook <player> <rank> [discord]   /rift whois <id>   /rift lockdown on|off   /rift lava on|off   /rift alarm all|reset",
            "/rift queen bind <player>   /rift rank member|specialist|officer <player>   /rift veil-ledger grant|revoke <leader>",
            "/rift fleet on|off|forceload|unload   /rift fleet ship <1-8> on|off   /rift queen on|off   /rift forceload [off|mail]",
            "/rift origin <x> <z>   /rift verify   /rift board   /rift recover   /rift setup   /rift teams   /riftmap all|<city>",
            "everyone: /idbook /kit /roster /ledger /mystatus /idcheck /riftkits /radio <backup|allclear|intruder|meet|supplies|heading|medic|lockdown> /bookmsg <faction|all|leaders|announce> /history /lastannouncement" };
        for (String l : lines) s.sendSuccess(() -> Component.literal(l).withStyle(ChatFormatting.LIGHT_PURPLE), false);
        return 1;
    }
}
