using HarmonyLib;
using Railroader.Modding;

namespace SylvaTie
{
    public sealed class ModEntry : IModEntryPoint
    {
        internal static IModLogger Log;
        private const string HarmonyId = "jamesplotts.sylvatie";
        private Harmony _harmony;

        public void OnModLoad(IModContext context)
        {
            Log = context.Log;
            _harmony = new Harmony(HarmonyId);
            _harmony.PatchAll(typeof(ModEntry).Assembly);
            Log.Info("Sylva Paperboard Tie-In loaded.");
        }

        public void OnModUnload()
        {
            CrossingPadManager.Reset();
            _harmony?.UnpatchAll(HarmonyId);
            _harmony = null;
            Log = null;
        }
    }
}
