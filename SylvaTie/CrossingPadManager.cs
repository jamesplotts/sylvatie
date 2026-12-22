using System;
using System.Collections.Generic;
using Game.Mow;
using Game.Progression;
using HarmonyLib;
using Helpers;
using Track;
using UnityEngine;
using UnityEngine.SceneManagement;

namespace SylvaTie
{
    internal static class CrossingPadManager
    {
        private const string CloneName = "SylvaTie_CrossingPad";
        private const string SourcePath = "World/Roads Sylva/Crossing Unprotected - Allen (1)/Crossing Pad";
        private const string FallbackSourceMarkerId = "M8dx";
        private const string MarkerId = "jamesplotts-sylvatie-crossing";
        private const string SegmentId = "jamesplotts/sylvatie/tie-2";
        private const float DistanceFromA = 92.22f;

        private static TrackConditionController _subscribedController;

        public static void Reset()
        {
            if (_subscribedController != null)
            {
                _subscribedController.OnConstructionStateChanged -= HandleConstructionStateChanged;
                _subscribedController = null;
            }
        }

        public static void Sync()
        {
            try
            {
                EnsureConstructionSubscription();

                Graph graph = Graph.Shared;
                if (graph == null)
                {
                    return;
                }

                TrackSegment seg = graph.GetSegment(SegmentId);
                if (seg == null)
                {
                    return;
                }

                bool shouldBeActive = seg.GroupEnabled
                    && seg.Available
                    && (seg.ConstructionState & TrackConstructionState.NeedsRails) == 0;

                Transform orig = FindSourcePad();
                if (orig == null || orig.parent == null)
                {
                    return;
                }

                Transform existing = orig.parent.Find(CloneName);
                GameObject padGo;
                bool created = false;
                if (existing == null)
                {
                    if (!shouldBeActive)
                    {
                        return;
                    }

                    bool origWasActive = orig.gameObject.activeSelf;
                    orig.gameObject.SetActive(false);
                    try
                    {
                        padGo = UnityEngine.Object.Instantiate(orig.gameObject, orig.parent);
                    }
                    finally
                    {
                        orig.gameObject.SetActive(origWasActive);
                    }

                    padGo.name = CloneName;
                    padGo.SetActive(false);

                    float clampedDist = Mathf.Clamp(DistanceFromA, 0.5f, Mathf.Max(0.5f, seg.GetLength() - 0.5f));
                    Location loc = new Location(seg, clampedDist, TrackSegment.End.A);
                    Graph.PositionRotation pr = graph.GetPositionRotation(loc);
                    padGo.transform.position = pr.Position.GameToWorld();
                    padGo.transform.rotation = Quaternion.identity;

                    TrackMarker marker = padGo.GetComponent<TrackMarker>();
                    if (marker != null)
                    {
                        marker.id = MarkerId;
                        marker.type = TrackMarkerType.Crossing;
                        marker.Location = loc;
                    }

                    created = true;
                }
                else
                {
                    padGo = existing.gameObject;
                }

                if (padGo.activeSelf != shouldBeActive)
                {
                    padGo.SetActive(shouldBeActive);
                    if (shouldBeActive)
                    {
                        TrackCurveMeshBuilder builder = padGo.GetComponent<TrackCurveMeshBuilder>();
                        builder?.Generate();
                        ModEntry.Log?.Info($"Activated crossing pad & whistle trigger '{CloneName}' on {SegmentId} at d={DistanceFromA:F2} m (created={created}).");
                    }
                }
            }
            catch (Exception ex)
            {
                ModEntry.Log?.Error($"CrossingPadManager.Sync failed: {ex}");
            }
        }

        private static void EnsureConstructionSubscription()
        {
            TrackConditionController current = TrackConditionController.Shared;
            if (current == _subscribedController)
            {
                return;
            }

            if (_subscribedController != null)
            {
                _subscribedController.OnConstructionStateChanged -= HandleConstructionStateChanged;
            }

            _subscribedController = current;
            if (_subscribedController != null)
            {
                _subscribedController.OnConstructionStateChanged += HandleConstructionStateChanged;
            }
        }

        private static void HandleConstructionStateChanged(TrackSegment segment, TrackConstructionState oldState)
        {
            if (segment != null && segment.id == SegmentId)
            {
                Sync();
            }
        }

        private static Transform FindSourcePad()
        {
            Transform byPath = FindFirstByPath(SourcePath);
            if (byPath != null)
            {
                return byPath;
            }

            TrackCurveMeshBuilder[] builders = UnityEngine.Object.FindObjectsByType<TrackCurveMeshBuilder>(
                FindObjectsInactive.Include,
                FindObjectsSortMode.None);

            Transform anyCrossing = null;
            for (int i = 0; i < builders.Length; i++)
            {
                TrackCurveMeshBuilder builder = builders[i];
                if (builder == null || builder.gameObject.name == CloneName)
                {
                    continue;
                }

                TrackMarker marker = builder.GetComponent<TrackMarker>();
                if (marker == null)
                {
                    continue;
                }

                if (marker.id == FallbackSourceMarkerId)
                {
                    return builder.transform;
                }

                if (anyCrossing == null && marker.type == TrackMarkerType.Crossing)
                {
                    anyCrossing = builder.transform;
                }
            }

            return anyCrossing;
        }

        private static Transform FindFirstByPath(string path)
        {
            List<Transform> matches = FindAllByPath(path);
            return matches.Count > 0 ? matches[0] : null;
        }

        private static List<Transform> FindAllByPath(string path)
        {
            var results = new List<Transform>();
            if (string.IsNullOrEmpty(path))
            {
                return results;
            }

            string[] parts = path.Split('/');
            int sceneCount = SceneManager.sceneCount;
            for (int s = 0; s < sceneCount; s++)
            {
                Scene scene = SceneManager.GetSceneAt(s);
                if (!scene.isLoaded)
                {
                    continue;
                }

                GameObject[] roots = scene.GetRootGameObjects();
                for (int r = 0; r < roots.Length; r++)
                {
                    if (roots[r].name == parts[0])
                    {
                        CollectRecursive(roots[r].transform, parts, 1, results);
                    }
                }
            }
            return results;
        }

        private static void CollectRecursive(Transform current, string[] parts, int index, List<Transform> results)
        {
            if (index >= parts.Length)
            {
                results.Add(current);
                return;
            }

            string wanted = parts[index];
            int count = current.childCount;
            for (int i = 0; i < count; i++)
            {
                Transform child = current.GetChild(i);
                if (child.name == wanted)
                {
                    CollectRecursive(child, parts, index + 1, results);
                }
            }
        }
    }

    [HarmonyPatch(typeof(MapFeatureManager), nameof(MapFeatureManager.HandleSnapshotProperties))]
    internal static class MapFeatureManagerSnapshotPatch
    {
        private static void Postfix()
        {
            CrossingPadManager.Sync();
        }
    }

    [HarmonyPatch(typeof(MapFeatureManager), "HandleFeatureEnablesChanged")]
    internal static class MapFeatureManagerChangedPatch
    {
        private static void Postfix()
        {
            CrossingPadManager.Sync();
        }
    }

    [HarmonyPatch(typeof(TrackConditionController), nameof(TrackConditionController.PopulateFromSnapshot))]
    internal static class TrackConditionPopulatePatch
    {
        private static void Postfix()
        {
            CrossingPadManager.Sync();
        }
    }
}
